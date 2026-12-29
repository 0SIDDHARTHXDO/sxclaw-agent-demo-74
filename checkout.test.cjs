const { test } = require('node:test');
const assert = require('node:assert/strict');
const { checkout } = require('./checkout.cjs');
test('discount', () => assert.equal(checkout(1000, 30), 700));
test('round to cents', () => assert.equal(checkout(999, 25), 749));
test('clamp low', () => assert.equal(checkout(600, -20), 600));
test('clamp high', () => assert.equal(checkout(50, 200), 0));
