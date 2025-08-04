/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './templates/**/*.html',   // ✅ your Django HTML files
    './tasks/**/*.py',         // ✅ optional: for class-based views
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
