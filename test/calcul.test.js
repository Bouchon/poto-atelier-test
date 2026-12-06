const { test } = require('node:test');
const assert = require('node:assert/strict');
const { additionner } = require('../src/calcul.js');

test('additionne deux nombres positifs', () => {
  assert.equal(additionner(2, 3), 5);
});

test('additionne des nombres négatifs et zéro', () => {
  assert.equal(additionner(-4, 0), -4);
  assert.equal(additionner(-2, -3), -5);
});
