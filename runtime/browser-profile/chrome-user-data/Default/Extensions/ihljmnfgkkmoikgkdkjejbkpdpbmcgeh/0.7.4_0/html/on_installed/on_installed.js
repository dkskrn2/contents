// function localize_welcome_page() {
//     document.documentElement.querySelector('[data-msg=installedHelloMessage]').innerHTML = chrome.i18n.getMessage('installedHelloMessage');
//     document.getElementById('hello-video').src = chrome.i18n.getMessage('installedHelloVideo');
// }
//
// window.addEventListener('load', localize_welcome_page);

function localize_welcome_page() {
    const messageElement = document.documentElement.querySelector('[data-msg=installedHelloMessage]');
    messageElement.innerHTML = chrome.i18n.getMessage('installedHelloMessage1');
    document.getElementById('hello-video').src = chrome.i18n.getMessage('installedHelloVideo');
}

window.addEventListener('load', function() {
    localize_welcome_page();
    const message1 = chrome.i18n.getMessage('installedHelloMessage1');
    const message2 = chrome.i18n.getMessage('installedHelloMessage2');

    const messages = [message1, message2];
    const messageElement = document.documentElement.querySelector('[data-msg=installedHelloMessage]');

    function setMessage(index) {
        messageElement.innerHTML = messages[index];
    }

    function showMessage() {
        setMessage(0);
        messageElement.style.opacity = 1;
        messageElement.style.display = 'block';

        setTimeout(function() {
            messageElement.style.opacity = 0;
            setTimeout(function() {
                setMessage(1);
                messageElement.style.opacity = 1;

                setTimeout(function() {
                    messageElement.style.opacity = 0;
                    setTimeout(showMessage, 500);
                }, 7300); // Second message duration (12s total - 4.7s first message)
            }, 500);
        }, 4700); // First message duration
    }

    showMessage();
});
