function startLoadingPage(args) {
    if (args.type === 1) {
        document.getElementById("listly-type").innerHTML = "Whole";
        document.getElementById("name").innerHTML = args.length;

    } else {
        document.getElementById("listly-type").innerHTML = "Part";
        document.getElementById("name").innerHTML = `${args.length} similar`;
    }
    document.getElementById("all-tabs").innerHTML = args.length;
    if (args.length > 1) document.getElementById("ready-tabs").innerHTML = 1;
}

function changeLoading(number) {
    document.getElementById("ready-tabs").innerHTML = number;
}

chrome.runtime.onMessage.addListener(receiveMessage);

function receiveMessage(request, sender, sendResponse) {
    switch (request.action) {
        case "loading":
            startLoadingPage(request.arguments);
            sendResponse({
                success: true,
                message: "LIST/Y: loading page started",
                data: { 
                	url: 5
                }
            });
            break;
        case "newReadyTab":
            const targetNumber = request.arguments.readyTabs; // The target number you want to reach
            const duration = 300; // The desired duration in milliseconds

            let currentNumber = 2; // The initial number
            if (targetNumber === 1 || targetNumber === 0) currentNumber = 1

            let increment = (targetNumber - currentNumber) / (duration / 10); // Increment per interval
            let intervalTime = 10; // Interval time in milliseconds

            const interval = setInterval(() => {
                currentNumber += increment; // Update the current number
                changeLoading(Math.round(currentNumber)); // Call your function to update the HTML with the current number
                
                if (currentNumber >= targetNumber) {
                    clearInterval(interval); // Stop the interval when the target number is reached
                }
            }, intervalTime);

            sendResponse({
                success: true,
                message: "LIST/Y: new items added",
                data: { 
                    url: 5
                }
            });
            break;
        default:
            return false; //No need to wait for 'sendResponse'
    }
    return true; //call 'sendResponse' later
}
