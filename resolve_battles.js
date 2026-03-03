const fs = require('fs');
let input = fs.readFileSync('index.html', 'utf8');

const newCode = `
            async function resolvePendingBattles() {
                if (!state.pendingBattles || state.pendingBattles.length === 0) return;
                
                // Group by target province IDs to allow joint attacks
                let battlesByTarget = {};
                for (let b of state.pendingBattles) {
                    let tid = b.targetProvince.id;
                    if (!battlesByTarget[tid]) battlesByTarget[tid] = [];
                    battlesByTarget[tid].push(b);
                }

                // Resolve each target sequentially so the UI doesn't overlap
                for (let tid in battlesByTarget) {
                    let group = battlesByTarget[tid];
                    let targetProv = group[0].targetProvince;
                    
                    // Combine attackers, gold, rice
                    let jointAttackers = [];
                    let jointGold = 0;
                    let jointRice = 0;
                    
                    // We use the first attacker's source as the "primary" source for now. 
                    // To be perfectly accurate, we could track origins, but merging them into one army simplifies the Battle System UI.
                    let primarySource = group[0].sourceProvince;

                    for (let b of group) {
                        jointAttackers.push(...b.attackers);
                        jointGold += b.carriedGold;
                        jointRice += b.carriedRice;
                    }

                    if (jointAttackers.length > 0) {
                        log(\`【合戦開始】\${targetProv.name}にて合戦が発生 (\${jointAttackers.length}部隊の侵攻)\`, 'warning');
                        await processBattle(jointAttackers, targetProv, jointGold, jointRice, primarySource, false);
                    }
                }

                state.pendingBattles = [];
                updateUI();
            }

            async function endTurn() {
`;

input = input.replace('async function endTurn() {', newCode);

const endTurnBody = `
                await resolvePendingBattles();
                
                // Prepare Turn Order
`;

input = input.replace('// Prepare Turn Order', endTurnBody);

fs.writeFileSync('index.html', input);
console.log('Injected resolvePendingBattles into endTurn');
