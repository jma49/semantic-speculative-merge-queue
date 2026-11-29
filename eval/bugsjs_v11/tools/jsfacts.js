'use strict';
// Static facts for the JavaScript port of the suspect ranker (eval/bugsjs_v11/ranker.py).
// Input (stdin): {"files": {relative path: source}}. Output (stdout): per file
//   functions: [{name, start_line, end_line, body_open, body_close, text_sha1, calls}]
//   tests:     [{full_title, calls}]   (mocha it()/specify() blocks)
//   error:     parse error message, if any
// A function's name is its own identifier, else the property, variable or key it
// is assigned to; anonymous callbacks are named "<anonymous>". `calls` lists
// callee names of bare calls f() and the property of member calls x.f(),
// including calls inside nested functions (as Python's ast.walk does).
const acorn = require('acorn');
const crypto = require('crypto');

function children(node) {
  const out = [];
  for (const key of Object.keys(node)) {
    if (key === 'type' || key === 'start' || key === 'end' || key === 'loc') continue;
    const value = node[key];
    if (Array.isArray(value)) {
      for (const item of value) if (item && typeof item.type === 'string') out.push(item);
    } else if (value && typeof value.type === 'string') {
      out.push(value);
    }
  }
  return out;
}

function propName(node) {
  if (!node) return null;
  if (node.type === 'Identifier') return node.name;
  if (node.type === 'Literal' && typeof node.value === 'string') return node.value;
  return null;
}

function calleeName(callee) {
  if (callee.type === 'Identifier') return callee.name;
  if (callee.type === 'MemberExpression' && !callee.computed) return propName(callee.property);
  return null;
}

function collectCalls(node, out) {
  if (node.type === 'CallExpression') {
    const name = calleeName(node.callee);
    if (name) out.add(name);
  }
  for (const child of children(node)) collectCalls(child, out);
  return out;
}

function stringValue(node) {
  if (!node) return null;
  if (node.type === 'Literal' && typeof node.value === 'string') return node.value;
  if (node.type === 'TemplateLiteral' && node.expressions.length === 0) return node.quasis[0].value.cooked;
  return null;
}

function analyse(source) {
  const ast = acorn.parse(source, {ecmaVersion: 'latest', sourceType: 'script', locations: true,
    allowHashBang: true, allowReturnOutsideFunction: true});
  const functions = [];
  const tests = [];
  function visit(node, parent, describes) {
    const isFn = node.type === 'FunctionDeclaration' || node.type === 'FunctionExpression' ||
      node.type === 'ArrowFunctionExpression';
    if (isFn) {
      let name = node.id ? node.id.name : null;
      if (!name && parent) {
        if (parent.type === 'AssignmentExpression' && parent.left.type === 'MemberExpression' && !parent.left.computed) {
          name = propName(parent.left.property);
        } else if (parent.type === 'AssignmentExpression' && parent.left.type === 'Identifier') {
          name = parent.left.name;
        } else if (parent.type === 'VariableDeclarator' && parent.id.type === 'Identifier') {
          name = parent.id.name;
        } else if ((parent.type === 'Property' || parent.type === 'MethodDefinition') && !parent.computed) {
          name = propName(parent.key);
        }
      }
      const text = source.slice(node.start, node.end);
      functions.push({
        name: name || '<anonymous>', start_line: node.loc.start.line, end_line: node.loc.end.line,
        body_open: node.body.type === 'BlockStatement' ? node.body.start : null,
        body_close: node.body.type === 'BlockStatement' ? node.body.end - 1 : null,
        text_sha1: crypto.createHash('sha1').update(text).digest('hex'),
        calls: Array.from(collectCalls(node.body, new Set())).sort(),
      });
    }
    let chain = describes;
    if (node.type === 'CallExpression' && node.callee.type === 'Identifier' && node.arguments.length >= 2) {
      const title = stringValue(node.arguments[0]);
      const callee = node.callee.name;
      if (title !== null && (callee === 'describe' || callee === 'context')) {
        chain = describes.concat([title]);
      } else if (title !== null && (callee === 'it' || callee === 'specify')) {
        const body = node.arguments[1];
        tests.push({full_title: describes.concat([title]).join(' '),
          calls: Array.from(collectCalls(body, new Set())).sort()});
      }
    }
    for (const child of children(node)) visit(child, node, chain);
  }
  visit(ast, null, []);
  return {functions, tests};
}

let input = '';
process.stdin.setEncoding('utf8');
process.stdin.on('data', (chunk) => { input += chunk; });
process.stdin.on('end', () => {
  const request = JSON.parse(input);
  const result = {};
  for (const path of Object.keys(request.files).sort()) {
    try {
      result[path] = analyse(request.files[path]);
    } catch (err) {
      result[path] = {functions: [], tests: [], error: String(err.message)};
    }
  }
  process.stdout.write(JSON.stringify(result));
});
