const fs = require('fs');
let input = fs.readFileSync('index.html', 'utf8');

// Remove or zero out visual pacing for AI
input = input.replace(/await new Promise\(r => setTimeout\(r, 100\)\); \/\/ Visual pacing/g, '');
input = input.replace(/await new Promise\(r => setTimeout\(r, 100\)\);/g, '');
input = input.replace(/await new Promise\(r => setTimeout\(r, 500\)\);/g, '');

// Process End-of-month logic
// First, Ensure pendingBattles is initialized in state
input = input.replace(/state\.mailbox \!== undefined/g, 'state.mailbox !== undefined && state.pendingBattles !== undefined');

let stateInitMatch = input.match(/(let state = \{[^;]+);/);
if (stateInitMatch && !stateInitMatch[0].includes('pendingBattles')) {
    input = input.replace(stateInitMatch[1], stateInitMatch[1].replace('mailbox: []', 'mailbox: [], pendingBattles: []'));
}

fs.writeFileSync('index.html', input);
console.log('Removed AI wait times and initialized pendingBattles');
