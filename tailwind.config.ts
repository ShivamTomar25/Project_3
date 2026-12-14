import type { Config } from 'tailwindcss';
const config: Config = { content: ['./src/**/*.{js,ts,jsx,tsx,mdx}'], theme: { extend: { colors: { ink:'#0F172A', blue:'#2563EB', canvas:'#F8FAFC' }, fontFamily: { sans:['Inter','ui-sans-serif','system-ui'] } } }, plugins: [] };
export default config;
