const fs = require('fs');
let input = fs.readFileSync('index.html', 'utf8');

// Additional UI fixes for gold displays
let out = input.replace(/金([+-]?)\s*\$?\{([^\}]+)\}/g, (match, sign, expr) => {
    // If it's already got strKan or something, skip it
    if (expr.includes('strKan')) return match;
    // Don't format raw prices in some contexts, but let's just format the common logs
    return `金${sign} \${strKan(${expr})}貫`;
});

// Specifically target logs where '金 - ${cost}' is used:
out = out.replace(/金 - \$\{cost\}/g, '金 - ${strKan(cost)}貫');
out = out.replace(/金 \+ \$\{Math\.floor\(amount \* rate\)\}/g, '金 + ${strKan(amount * rate)}貫');
out = out.replace(/\(金 \+ \$\{gain\}\)/g, '(金 + ${strKan(gain)}貫)');

// Add missing "貫" to specific dash labels
out = out.replace(/id="dash-gold">(\$\{strKan\(p\.gold\)\})<\/span>/g, 'id="dash-gold">$1貫</span>');

// Replace {p.rice} displays with `{p.rice}石`
out = out.replace(/id="dash-rice">(\$\{p\.rice\})<\/span>/g, 'id="dash-rice">$1石</span>');
out = out.replace(/val-rice">(\$\{p\.rice\})<\/span>/g, 'val-rice">$1石</span>');

// Fix sliders for Gold (to allow fine control of decimals, we need to rethink slider if it's used for gold)
// Let's check where sliders are used.
fs.writeFileSync('index.html', out);
console.log('UI log replacements complete');
