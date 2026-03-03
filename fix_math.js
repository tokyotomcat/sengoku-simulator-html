const fs = require('fs');
let input = fs.readFileSync('index.html', 'utf8');

// For sliders maxing out at gold, `strKan(p.gold)` is a string causing NaN in min/max logic or integer jumps. Let's fix sliders where max=${strKan(p.gold)} to just be Math.floor(p.gold) to represent whole Kan.
input = input.replace(/max="\$\{strKan\(p\.gold\)\}"/g, 'max="${Math.floor(p.gold)}"');
input = input.replace(/max="\$\{max\}"/g, (match, p1) => {
    // If 'max' was defined as Math.floor(p.gold / x), it's already an integer.
    return match;
});

// Fix floating point slider value parsing in processAction
// `parseInt(document.getElementById('amount-slider').value)` -> if we use Kan for sliders, parseInt is fine for the slider output since it steps by 1 Kan.
// But we want to make sure the user knows they are giving Kan.
// Let's ensure executeDiplomacy receives `val` as integer Kan.

fs.writeFileSync('index.html', input);
console.log('Fixed slider max values for gold.');
