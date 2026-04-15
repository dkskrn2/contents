// UI 업데이트 함수
function updateUI(links) {
    console.log('Updating UI with links:', links.length);
    const linksWord = links.length === 1 ? 'URL' : 'URLs';
    const message_linkSelected = chrome.i18n.getMessage('openTabsConfirmHeaderLinkSelected');
    document.getElementById('header-text').textContent = `${links.length} ${linksWord} ${message_linkSelected}`;

    const linksList = document.getElementById('links-list');
    linksList.innerHTML = '';

    links.forEach(link => {
        const li = document.createElement('li');
        li.className = 'link-item fs-6';
        li.textContent = link.url;
        linksList.appendChild(li);
    });
}


// 링크 데이터 처리 및 이벤트 처리
// 링크 데이터 처리 및 이벤트 처리
document.addEventListener('DOMContentLoaded', function () {
    let selectedLinks = [];
    console.log('Confirm iframe loaded');

    // 모든 메시지 처리를 위한 단일 이벤트 리스너
    window.addEventListener('message', function (event) {
        console.log('Confirm iframe received message:', event.data);

        if (event.data.type === 'links') {
            selectedLinks = event.data.links;
            updateUI(selectedLinks);
        } else if (event.data.type === 'copySuccess') {
            // 복사 성공 표시
            const copyButton = document.getElementById('copy-links-button');
            const message_linkCopied = chrome.i18n.getMessage('openTabsConfirmHeaderLinkCopied');
            copyButton.textContent = message_linkCopied;
            copyButton.disabled = false;
            copyButton.classList.remove('btn-custom-gray');
            copyButton.classList.add('btn-custom-green');
            copyButton.classList.add('text-white');
        } else if (event.data.type === 'copyError') {
            // 복사 실패 표시
            const copyButton = document.getElementById('copy-links-button');
            const message_linkCopyFailed = chrome.i18n.getMessage('openTabsConfirmHeaderLinkCopyFailed');
            copyButton.textContent = message_linkCopyFailed;
            copyButton.disabled = false;
            copyButton.classList.remove('btn-custom-gray');
            copyButton.classList.add('btn-danger');
        }
    });

    // 클립보드에 복사 버튼 이벤트
    document.getElementById('copy-links-button').addEventListener('click', function () {
        const linksText = selectedLinks.map(link => link.url).join('\n');

        // 부모 창에 복사 요청 메시지 전송
        window.parent.postMessage({
            type: 'copy',
            text: linksText
        }, '*');

        // 버튼 스타일 변경 (복사 시작 표시)
        const copyButton = document.getElementById('copy-links-button');
        const message_linkCopying = chrome.i18n.getMessage('openTabsConfirmHeaderLinkCopying');
        copyButton.textContent = message_linkCopying;
        copyButton.disabled = true;
    });

    // 탭으로 열기 버튼 이벤트
    document.getElementById('open-links-button').addEventListener('click', function () {
        window.parent.postMessage({type: 'open', links: selectedLinks}, '*');
    });

    // 부모에게 로드 완료 메시지 전송
    console.log('Sending loaded message to parent');
    window.parent.postMessage({type: 'loaded'}, '*');
});

