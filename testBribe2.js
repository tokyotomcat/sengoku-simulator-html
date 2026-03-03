const puppeteer = require('puppeteer');

(async () => {
  const browser = await puppeteer.launch({headless: true});
  const page = await browser.newPage();
  
  page.on('console', msg => {
      if (msg.text().includes('PAGE LOG') || msg.text().includes('Uncaught') || msg.text().includes('TypeError')) {
          console.log('PAGE LOG:', msg.text());
      }
  });

  await page.goto('file:///Users/tokyotomcat/Documents/git/slg/index.html');
  
  // Select Nobunaga
  await page.evaluate(() => {
     let nobunagaOpt = Array.from(document.querySelectorAll('#start-screen .cmd-btn')).find(b => b.innerText.includes('織田信長'));
     if (nobunagaOpt) nobunagaOpt.click();
  });
  
  await page.waitForTimeout(500);

  // Send a bribe via queueMail
  await page.evaluate(() => {
      let sP = mapData.find(p => p.id === 8); // Owari
      let sA = allBushos.find(b => b.name === '織田信長');
      let tP = mapData.find(p => p.id === 21); // Mino
      let tD = allBushos.find(b => b.name === '斎藤道三');
      
      queueMail({
          type: 'bribe_req',
          fromOwner: PLAYER_ID,
          fromProvId: 8,
          toProvId: 21, // Direct to Busho
          actorUid: sA.uid,
          targetUid: tD.uid,
          data: { amount: 500 }
      }, 0);
  });

  // End Turn
  await page.evaluate(() => endTurn());
  await page.waitForTimeout(500);

  // After processing, check if there is a bribe_reply in playerInbox
  let inbox = await page.evaluate(() => JSON.stringify(state.playerInbox));
  console.log("INBOX AFTER TURN:", inbox);

  await browser.close();
})();
