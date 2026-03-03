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

  // Inject a successful bribe reply directly into the player's inbox
  await page.evaluate(() => {
      let sA = allBushos.find(b => b.name === '織田信長');
      let tD = allBushos.find(b => b.name === '斎藤道三');
      
      state.playerInbox = [{
          type: 'bribe_reply',
          fromOwner: tD.owner, // Enemy Faction
          toOwner: PLAYER_ID,
          fromProvId: 21,
          toProvId: 8,
          actorUid: tD.uid, // The bribed person
          targetUid: sA.uid, // The player agent
          data: { accepted: true }
      }];
  });

  // Now click the mailbox button
  await page.click('#sys-mailbox-btn');
  await page.waitForTimeout(500);

  // Click the first mail in the list
  await page.evaluate(() => {
      document.querySelector('#mailbox-list-container > div').click();
  });
  await page.waitForTimeout(500);

  // Click confirm
  await page.evaluate(() => {
      document.querySelector('#mailbox-detail-actions .confirm-btn').click();
  });
  await page.waitForTimeout(500);

  // Check if Saito Dosan is now owned by PLAYER_ID
  let dosanOwner = await page.evaluate(() => {
      return allBushos.find(b => b.name === '斎藤道三').owner;
  });
  let playerId = await page.evaluate(() => PLAYER_ID);
  
  console.log("DOSAN OWNER:", dosanOwner);
  console.log("PLAYER ID:", playerId);
  if (dosanOwner === playerId) {
      console.log("SUCCESS! Saito Dosan defected to the player.");
  } else {
      console.log("FAIL! Saito Dosan is still owned by:", dosanOwner);
  }

  await browser.close();
})();
