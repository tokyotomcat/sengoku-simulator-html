const fs = require('fs');

let input = fs.readFileSync('index.html', 'utf8');

const taiko_power = {
    0: 23, 1: 45, 2: 24, 3: 14, 4: 36, 5: 10, 6: 57, 7: 2, 8: 57, 9: 29,
    10: 26, 11: 15, 12: 7, 13: 23, 14: 19, 15: 67, 16: 9, 17: 38, 18: 39, 19: 55,
    20: 78, 21: 54, 22: 4, 23: 41, 24: 50, 25: 37, 26: 167, 27: 32, 28: 8, 29: 50,
    30: 35, 31: 21, 32: 38, 33: 39, 34: 2, 35: 26, 36: 11, 37: 11, 38: 9, 39: 11,
    40: 18, 41: 11, 42: 1, 43: 36, 44: 19, 45: 24, 46: 18, 47: 19, 48: 19, 49: 17,
    50: 13, 51: 24, 52: 6, 53: 18, 54: 12, 55: 36, 56: 10, 57: 14, 58: 40, 59: 33,
    60: 26, 61: 32, 62: 34, 63: 11, 64: 17, 65: 27, 66: 1, 67: 1
};

let replacement = '';
for (let i = 0; i <= 67; i++) {
    let regex = new RegExp(i + ": { power: \\d+, commerce: (\\d+), population: \\d+, kawayoke: (\\d+), hiden: (\\d+), terrain: '(.+?)' },?");
    let match = input.match(regex);
    if (match) {
        let comm = match[1];
        let kaw = match[2];
        let hid = match[3];
        let ter = match[4];
        
        let kokudaka = Math.floor(taiko_power[i] * 10000 * 0.85); 
        let pop = Math.floor(kokudaka * 0.6); 
        
        replacement += `                ${i}: { power: ${kokudaka}, commerce: ${comm}, population: ${pop}, kawayoke: ${kaw}, hiden: ${hid}, terrain: '${ter}' }${i<67?',':''}\n`;
    }
}

const startStr = "const HISTORICAL_PROVINCE_STATS = {";
const endStr = "            };";

let lines = input.split('\n');
let startIdx = -1;
let endIdx = -1;
for (let i = 0; i < lines.length; i++) {
    if (lines[i].includes(startStr)) startIdx = i;
    if (startIdx !== -1 && i > startIdx && lines[i].includes(endStr)) {
        endIdx = i;
        break;
    }
}

if (startIdx !== -1 && endIdx !== -1) {
    let before = lines.slice(0, startIdx + 1).join('\n') + '\n';
    let after = '\n' + lines.slice(endIdx).join('\n');
    let out = before + replacement + after;
    fs.writeFileSync('index.html', out);
    console.log('Successfully updated index.html');
} else {
    console.log('Could not find HISTORICAL_PROVINCE_STATS block');
}
