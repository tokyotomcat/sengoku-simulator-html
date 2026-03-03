let state = { year: 1, month: 3, isEndOfMonth: false, mailbox: [], playerInbox: [] };
function queueMail(mailObj, delayPhases = 1) {
    let openYear = state.year;
    let openMonth = state.month;
    let openIsEndOfMonth = state.isEndOfMonth;

    for (let i = 0; i < delayPhases; i++) {
        if (!openIsEndOfMonth) {
            openIsEndOfMonth = true;
        } else {
            openIsEndOfMonth = false;
            openMonth++;
            if (openMonth > 12) {
                openMonth = 1;
                openYear++;
            }
        }
    }
    mailObj.openYear = openYear;
    mailObj.openMonth = openMonth;
    mailObj.openIsEndOfMonth = openIsEndOfMonth;
    state.mailbox.push(mailObj);
}

function processMailboxAsync() {
    console.log(`[PROCESS] start month=${state.month} isEndOfMonth=${state.isEndOfMonth} mailbox=`, JSON.stringify(state.mailbox));
    let mailProcessedThisLoop = true;
    while (mailProcessedThisLoop) {
        mailProcessedThisLoop = false;
        let processingMail = [];
        let remainingMail = [];

        for (let mail of state.mailbox) {
            let isReady = false;
            if (state.year > mail.openYear) {
                isReady = true;
            } else if (state.year === mail.openYear) {
                if (state.month > mail.openMonth) {
                    isReady = true;
                } else if (state.month === mail.openMonth) {
                    if (state.isEndOfMonth) {
                        if (mail.openIsEndOfMonth || !mail.openIsEndOfMonth) isReady = true;
                    } else {
                        if (!mail.openIsEndOfMonth) isReady = true;
                    }
                }
            }

            if (isReady) {
                processingMail.push(mail);
            } else {
                remainingMail.push(mail);
            }
        }

        state.mailbox = remainingMail;
        if (processingMail.length === 0) break;

        mailProcessedThisLoop = true;
        let playerMessages = [];

        for (let mail of processingMail) {
            console.log("  [PROCESS] processing mail:", mail.type, "openMonth=", mail.openMonth, "openIsEnd=", mail.openIsEndOfMonth);
            if (mail.type === 'alliance_req') {
                // AI receives req, queues reply with delay 0 (same behavior as distance=1)
                queueMail({ type: 'alliance_reply', toOwner: 0 }, 0); 
            } else if (mail.toOwner === 0) {
                // player receives
                playerMessages.push(mail);
            }
        }

        if (playerMessages.length > 0) {
            state.playerInbox.push(...playerMessages);
        }
    }
    console.log(`[PROCESS] end playerInbox=`, JSON.stringify(state.playerInbox));
}

// 1. Month 3, Player sends Alliance Req with delay 0
console.log("--- Player sends request ---");
queueMail({ type: 'alliance_req', toOwner: 1 }, 0); 

// 2. Month 3 ends, processMailboxAsync
console.log("\n--- Turn End (Month 3) ---");
state.isEndOfMonth = true;
processMailboxAsync();

// 3. Next Turn (Month 4 starts)
console.log("\n--- Next Turn (Month 4) ---");
state.isEndOfMonth = false;
state.month++;
processMailboxAsync();

