/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        canara: { DEFAULT: '#003087', light: '#005eb8' },
      },
    },
  },
  plugins: [],
}
