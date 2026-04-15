let dashboardController = async function() {
	// Arguments for Listly
	let notice_title = await getListlyNotice('title');
    let notice_link = await getListlyNotice('link');
    // let notice_date = await getListlyNotice('created');

	let action;
	// let navtab_id;
	// let access_cookie = true;
	// let as_table = false;
	let payment = await getListlyService('payment');
	let service_name = payment.service;
	let is_paid_plan = payment.is_paid_plan;
	// console.log(is_paid_plan, typeof(is_paid_plan));
	let usage = await getListlyService('usage');
	let free_usage = await getListlyService('free_usage');
	let lightplan_launched = free_usage ? true : false;

	let navtab_id = await getPopupState('navtabId');
    let access_cookie = await getPopupState('accessCookie');  // allow cookie for signed-in user
    let as_table = await getPopupState('asTable');
	// console.log('navtab_id, access_cookie, as_table', navtab_id, access_cookie, as_table);

	// Show a notice
    logMessage('Notice Title:', notice_title);
    if (notice_title) {
        $('#notice_link').attr('href', notice_link);    // open external link
		$('#notice_title').text(notice_title);
        $('#notice').show();
    } else {
        $('#notice').hide();
    }

	$('#listly-one').click(function() {
		// Remember NavTab selected
		navtab_id = $(this).attr('id');
		updateNavtabView(navtab_id, service_name, is_paid_plan, usage.available, usage.total, lightplan_launched, free_usage);		// Render first
		updatePopupState('navtabId', navtab_id);	// Save later

	});

	$('#listly-tabs').click(function() {
		// Remember NavTab selected
		navtab_id = $(this).attr('id');
		updateNavtabView(navtab_id, service_name, is_paid_plan, usage.available, usage.total, lightplan_launched, free_usage);		// Render first
		updatePopupState('navtabId', navtab_id);

	});

	// Go Billing page
	$("#usage").unbind('click');
	$("#usage").click(function(event) {
		event.preventDefault();
		goBilling();
	});
	// Go Billing page
	$("#subscription").unbind('click');
	$("#subscription").click(function(event) {
		event.preventDefault();
		goBilling();
	});

	// Go Databoard page
	$("#databoard").unbind('click');
	$("#databoard").click(function(event) {
		event.preventDefault();
		goDataboard();
	});

	// Logout Clicked
	$("#logout").unbind('click');
	$("#logout").click(function(event) {
		event.preventDefault();
		logOut();
	});

	// Listly Whole Multi Tabs Clicked
	$("#listly-all-tabs").unbind('click');
	$("#listly-all-tabs").click(function(event) {
		// listlyAllTabs();

		// event.preventDefault();
		// action = 'getAllTabs';
		// listlyMultiTabs(action, access_cookie, as_table);

		// // Track Event
        // ga('send', 'event', 'regular_chrome', 'click', 'listly_btn');
	});

	$('#listly-tabs-part').click(async function(event) {
        event.preventDefault();

        // Check if usage is available for Tabs extraction
        if (usage.available <= 0) {
            TabsNoUrlModal();
            return;
        }

        // 유사 탭 개수 확인
        chrome.runtime.sendMessage({
            action: "getSimilarTabsCount",
            arguments: {}
        }, function(response) {
            if (response && response.success) {
                const tabCount = response.data.count;
                const availableUrls = usage.available;

                // 탭 개수가 크레딧보다 많으면 부족 모달 표시
                if (tabCount > availableUrls) {
                    TabsInsufficientUrlModal(tabCount, availableUrls);
                    return;
                }

                // 크레딧이 충분하면 정상 진행
                action = 'ListlyTabsPart';
                listlyMultiTabs(action, access_cookie, as_table);
            } else {
                // 에러 발생 시 기존 방식으로 진행
                action = 'ListlyTabsPart';
                listlyMultiTabs(action, access_cookie, as_table);
            }
        });
    });

	// Listly Clicked
	$("#listly").unbind('click');
	$("#listly").click(function(event) {
		event.preventDefault();
		action = 'ListlyWhole';
		Listly(action, access_cookie, as_table);	// action = getEntireHTML

		// // Track Event
        // ga('send', 'event', 'regular_chrome', 'click', 'listly_btn');
	});

	// Listly Part Clicked
	$("#listly-part").unbind('click');
	$("#listly-part").click(function(event) {
		event.preventDefault();
		action = 'ListlyPart';
		Listly(action, access_cookie, as_table);

		// // Track Event
        // ga('send', 'event', 'regular_chrome', 'click', 'listly-part_btn');
	});

	// Listly Tabs Open Clicked
    $("#listly-tabs-open").unbind('click');
    $("#listly-tabs-open").click(function(event) {
        event.preventDefault();

        // 현재 활성 탭 가져오기
        chrome.tabs.query({active: true, currentWindow: true}, (tabs) => {
            const activeTab = tabs[0];

            // 모달 창 생성 메시지 보내기
            chrome.tabs.sendMessage(activeTab.id, {message: 'openModal'});

            // 팝업 닫기
            window.close();
        });
    });


	// When Table-like Clicked (signed in)
	$("#table-toggle input").change(function () {
		// Remember AsTable selected
		as_table = !as_table;
		updateAsTableView(as_table);
		updatePopupState('asTable', as_table);
	});


	// When Access-cookie Clicked (signed out)
	$("#access-cookie input").change(function () {
		// Remember AccessCookie selected
		access_cookie = !access_cookie;
		updateAccessCookieView(access_cookie);
		updatePopupState('accessCookie', access_cookie);
	});

	showUserDetail(lightplan_launched, free_usage, usage, service_name, is_paid_plan, navtab_id, access_cookie, as_table);
}


function showUserDetail(lightplan_launched, free_usage, usage, service_name, is_paid_plan, navtab_id, access_cookie, as_table) {
	// Render Popup View
	updateNavtabView(navtab_id, service_name, is_paid_plan, usage.available, usage.total, lightplan_launched, free_usage);
	updateAsTableView(as_table);
	updateAccessCookieView(access_cookie);
}

function updateNavtabView(navtab_id, service_name, is_paid_plan, usage_available, usage_total, lightplan_launched, free_usage) {
	let service = $('#service');
	let available = $('#available');

	service.html(service_name);

	// By navTab
	if (navtab_id == 'listly-tabs') {
		$("#listly-one").prop("checked", false);
		$("#listly-tabs").prop("checked", true);
		$("label.hovertext").removeClass("hovertext");
		$("label[for='listly-tabs']").addClass("icon-selected");
		$("#multi-tabs").show();
		$("#one-tabs").hide();
		// $("#listly-part-tabs").addClass("tabs-selected");
		$("#listly-tabs-part").addClass("tabs-selected");

		// "What's Tabs"
		$("#parts-introduction").hide();
		$("#tabs-introduction").show();
		// "Save Cookie"
		$("#access-cookie-left").hide();
		$("#access-cookie").hide();

		if (lightplan_launched) {	// Light-plan 런칭 이전에는 Free plan 사용자 중 usage_available > 0 인 경우가 존재함  @ToDo: 3개월 후 해당 조건 삭제
			if (is_paid_plan) {
				const available_txt = usage_available + ' / ' + usage_total;
				available.html(available_txt);
			} else {
				const available_txt = chrome.i18n.getMessage('needUpgrade');
				available.html(available_txt);
			}
		} else {
			const available_txt = usage_available + ' / ' + usage_total;
			available.html(available_txt);
		}
	} else {
		$("#listly-one").prop("checked", true);
		$("#listly-tabs").prop("checked", false);
		$("label[for='listly-tabs']").addClass("hovertext");
		$("label.icon-selected").removeClass("icon-selected");
		$("#one-tabs").show();
		$("#multi-tabs").hide();
		// $("#listly-part-tabs").removeClass("tabs-selected");
		$("#listly-tabs-part").removeClass("tabs-selected");

		// Hide "What's Tabs"
		$("#tabs-introduction").hide();
		$("#parts-introduction").show();
		// "Save Cookie"
		$("#access-cookie-left").show();
		$("#access-cookie").show();
		$("#access-cookie input").prop("disabled", false);

		if (lightplan_launched) {
			if (is_paid_plan) {
				const available_txt = chrome.i18n.getMessage('availableUnlimited');
				available.html(available_txt);
			} else {
				const free_usage_available = free_usage.available;
				const free_usage_total = free_usage.total;
				const free_usage_available_shown = (free_usage_available > 0) ? free_usage_available : 0;
				const available_txt = free_usage_available_shown + ' / ' + free_usage_total;
				available.html(available_txt);
			}
		} else {
			const available_txt = chrome.i18n.getMessage('availableUnlimited');
			available.html(available_txt);
		}
	}
}

function updateAsTableView(as_table) {
	// By asTable
	if (as_table) {
		$("#table-toggle input").prop("checked", true);
		$("#table-toggle-left span.toggle-label").addClass("table-on");
		$("button#listly").addClass("table-on");
		$("button#listly-part").addClass("table-on");
		// $("button#listly-part-tabs").addClass("table-on");
		$("button#listly-tabs-part").addClass("table-on");
	} else {
		$("#table-toggle input").prop("checked", false);
		$("#table-toggle-left span.toggle-label").removeClass("table-on");
		$("button#listly").removeClass("table-on");
		$("button#listly-part").removeClass("table-on");
		// $("button#listly-part-tabs").removeClass("table-on");
		$("button#listly-tabs-part").removeClass("table-on");
	}
}

function updateAccessCookieView(access_cookie) {
	// By accessCookie
	if (access_cookie) {
		$("#access-cookie input").prop("checked", true);
		$("#access-cookie-left span").addClass("table-on");
	} else {
		$("#access-cookie input").prop("checked", false);
		$("#access-cookie-left span").removeClass("table-on");
	}
}

async function TabsInsufficientUrlModal(tabCount, availableUrls) {
    let query_options = { active: true, lastFocusedWindow: true };
    let tabs = await chrome.tabs.query(query_options);

    const shortage = tabCount - availableUrls;

    chrome.tabs.sendMessage(tabs[0].id, {
        message: 'TabsInsufficientUrlModal',
        data: {
            tabCount: tabCount,
            available: availableUrls,
            shortage: shortage
        }
    });

    window.close();
}

async function TabsNoUrlModal() {
    let query_options = { active: true, lastFocusedWindow: true };
    let tabs = await chrome.tabs.query(query_options);

    chrome.tabs.sendMessage(tabs[0].id, {
        message: 'TabsNoUrlModal'
    });

    window.close();
}