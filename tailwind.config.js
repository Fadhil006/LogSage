/** @type {import('tailwindcss').Config} */
export default {
  darkMode: 'class',
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: "#154001",
        olive: "#154001",
        secondary: "#877C46",
        gold: "#877C46",
        background: "#e8e3da",
        offwhite: "#f2ede4",
        deepgreen: "#1a5002",
        taupe: "#A09D8F",
      },
      fontFamily: {
        heading: ['"Cabinet Grotesk"', 'system-ui', 'sans-serif'],
        body: ['"Happy Times"', 'Georgia', 'serif'],
        sans: ['"Happy Times"', 'Georgia', 'serif'],
      },
      borderRadius: {
        DEFAULT: '1.25rem',
        'lg': '1.25rem',
        'xl': '1.25rem',
        'full': '9999px',
      },
    },
  },
  plugins: [],
}