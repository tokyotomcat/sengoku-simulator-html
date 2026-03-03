const fs = require('fs');

let html = fs.readFileSync('index.html', 'utf8');

// Replace 国${obj.id} with ${obj.name}
html = html.replace(/国\$\{([^}]+)\.id\}/g, "${\\$1.name}");

// Replace getProvinceName
html = html.replace(
    /function getProvinceName\(id\) \{\s*return `国\$\{id\}`;\s*\}/g,
    `function getProvinceName(id) {
            let p = mapData.find(m => m.id === id);
            return p ? p.name : \`国\${id}\`;
        }`
);

fs.writeFileSync('index.html', html);
console.log('Fixed names');
