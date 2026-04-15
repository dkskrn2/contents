// 링크들을 중복 제거하는 함수
function openLinksUniqueLinks(links) {
    const uniqueUrls = new Set();
    const result = [];

    for (const link of links) {
        if (!uniqueUrls.has(link.url)) {
            uniqueUrls.add(link.url);
            result.push(link);
        }
    }

    return result;
}

// 탭을 열기 위한 함수 (딜레이 적용)
function openLinksOpenTab(urls, delay, windowId, openerTabId) {
    if (urls.length === 0) return;

    const url = urls.shift().url;

    chrome.tabs.create({
        windowId,
        url: url,
        active: false,
        openerTabId: delay === 0 ? openerTabId : undefined // 딜레이가 있을 경우 openerTabId 생략
    });

    if (urls.length > 0) {
        // 0.5초 처리를 위해 소수점 지원
        const delayMs = parseFloat(delay) * 1000;
        setTimeout(() => {
            openLinksOpenTab(urls, delay, windowId, openerTabId);
        }, delayMs);
    }
}

// 메시지 리스너 추가
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
    if (request.message === "activate") {
        // 중복 링크 제거
        const uniqueUrls = openLinksUniqueLinks(request.urls);

        if (uniqueUrls.length === 0) {
            return;
        }

        // 현재 윈도우에서 탭 열기
        chrome.windows.getCurrent((window) => {
            openLinksOpenTab(uniqueUrls, request.delay, window.id, sender.tab.id);
        });
    } else if (request.message === "getSettings") {
        // 설정 가져오기
        chrome.storage.sync.get({
            key: 90, // 기본값: Z 키
            delay: 0.5 // 기본값: 0.5초 딜레이
        }, (settings) => {
            sendResponse(settings);
        });
        return true; // 비동기 응답을 위해 true 반환
    } else if (request.message === "saveSettings") {
        // 설정 저장하기
        chrome.storage.sync.set({
            key: request.settings.key,
            delay: request.settings.delay
        }, () => {
            sendResponse({success: true});

            // 활성 탭만 업데이트 (모든 탭에 메시지 보내기 대신)
            chrome.tabs.query({active: true, currentWindow: true}, (tabs) => {
                if (tabs.length > 0) {
                    chrome.tabs.sendMessage(tabs[0].id, {
                        message: "updateSettings",
                        settings: request.settings
                    }).catch(() => {
                        // 오류 무시
                    });
                }
            });
        });
        return true; // 비동기 응답을 위해 true 반환
    }
});