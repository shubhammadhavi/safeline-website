module.exports = [{
  files: ['**/*.js', '**/*.cjs'],
  rules: {
    'no-unreachable': 'error', 'no-dupe-keys': 'error',
    'no-duplicate-case': 'error', 'no-const-assign': 'error',
    'valid-typeof': 'error', 'no-func-assign': 'error'
  }
}]
