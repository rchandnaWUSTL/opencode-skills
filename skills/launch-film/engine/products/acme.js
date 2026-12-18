'use strict';
// Shared product config for every film about this product. Films load it with `uses: ['products/acme.js']`.
// Replace the theme with your real design system tokens and the logos with your official marks (inline SVG).
registerProduct({
  name: 'Acme Cloud',
  theme: {brand: '#4f46e5', 'brand-text': '#c7c4f5', glow: 'rgba(79,70,229,.30)'},
  fonts: [],   // e.g. [{family: 'Brand Sans', src: 'fonts/BrandSans-Regular.woff2', weight: 400}] then theme.font
  shell: {org: 'northwind-platform', nav: 'project', project: 'checkout-service', active: 'Overview', avatar: 'JD'},
});
