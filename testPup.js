const puppeteer = require('puppeteer');

(async () => {
  const browser = await puppeteer.launch({headless: true});
  const page = await browser.newPage();
  
  page.on('console', msg => {
      if (msg.text().includes('[DEBUG]') || msg.text().includes('Uncaught') || msg.text().includes('TypeError')) {
          console.log('PAGE LOG:', msg.text());
      }
  });

  await page.goto('file:///Users/tokyotomcat/Documents/git/slg/index.html');
  
  // Select Nobunaga
  await page.evaluate(() => {
      diploFactionId = null; // reset
  });
  await page.click('#start-screen div.cmd-btn:nth-child(2)'); // Nobunaga is 2nd? Wait, better click explicitly
  await page.evaluate(() => {
     let nobunagaOpt = Array.from(document.querySelectorAll('#start-screen .cmd-btn')).find(b => b.innerText.includes('織田信長'));
     nobunagaOpt.click();
  });
  
  await page.waitForTimeout(500);

  // End turn Month 1
  await page.click('#sys-end-turn-btn');
  await page.waitForTimeout(500);

  // End turn Month 2
  await page.click('#sys-end-turn-btn');
  await page.waitForTimeout(500);

  // Month 3! Let's execute alliance directly using the functions to avoid UI issues
  await page.evaluate(() => {
      // simulate prepAgentDiplomacy('alliance')
      let sP = mapData.find(p => p.id === 8); // Owari
      let sA = allBushos.find(b => b.name === '織田信長');
      
      let tP = mapData.find(p => p.id === 21); // Mino
      let tD = allBushos.find(b => b.name === '斎藤道三');
      
      diploSource = { province: sP, agent: sA };
      diploTarget = { province: tP, busho: tD };
      diploType = 'alliance';
      
      executeDiplomacy('alliance');
  });

  await page.waitForTimeout(500);
  
  console.log("SENDING END TURN FOR MONTH 3...");
  await page.click('#sys-end-turn-btn');
  
  await page.waitForTimeout(1000);
  
  let inbox = await page.evaluate(() => JSON.stringify(state.playerInbox));
  console.log("FINAL INBOX:", inbox);
  
  await browser.close();
})();
