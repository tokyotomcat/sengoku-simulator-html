const fs = require('fs');

let input = fs.readFileSync('index.html', 'utf8');

// The goal here is to carefully replace UI occurrences of `{p.gold}`, `{p.gold} `, `{amount}` etc where they refer to gold 
// with strKan() and add "貫" where necessary. I will rely on Python/Node text processing to be precise but fast.

let out = input.replace(/\{p\.gold\}/g, '{strKan(p.gold)}');
out = out.replace(/\{playerProv\.gold\}/g, '{strKan(playerProv.gold)}');
out = out.replace(/val-gold" id="dash-gold">(\$\{strKan\(p\.gold\)\})<\/span>/g, 'val-gold" id="dash-gold">$1貫</span>');
out = out.replace(/<span class="stat-value val-gold">(\$\{strKan\(p\.gold\)\})<\/span>/g, '<span class="stat-value val-gold">$1貫</span>');

fs.writeFileSync('index.html', out);
console.log('Successfully updated index.html UI templates for gold');
