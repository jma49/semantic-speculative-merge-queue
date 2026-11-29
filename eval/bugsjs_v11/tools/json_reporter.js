'use strict';
// Minimal mocha reporter (works with mocha 1.x-5.x): writes every test outcome
// and failure stack as JSON to the file named by SSMQ_REPORT.
var fs = require('fs');
var path = require('path');
var Base = null;
try {
  // The project's own mocha Base reporter keeps the runner's statistics and exit path intact.
  Base = require(path.join(process.cwd(), 'node_modules', 'mocha', 'lib', 'reporters', 'base'));
} catch (err) {
  Base = null;
}
module.exports = function SsmqReporter(runner) {
  if (Base) Base.call(this, runner);
  var results = [];
  runner.on('pass', function (test) {
    results.push({full_title: test.fullTitle(), state: 'passed'});
  });
  runner.on('fail', function (test, err) {
    results.push({full_title: test.fullTitle(), state: 'failed',
      hook: test.type === 'hook', message: String(err && err.message || err),
      stack: String(err && err.stack || '')});
  });
  runner.on('end', function () {
    fs.writeFileSync(process.env.SSMQ_REPORT, JSON.stringify(results));
  });
};
