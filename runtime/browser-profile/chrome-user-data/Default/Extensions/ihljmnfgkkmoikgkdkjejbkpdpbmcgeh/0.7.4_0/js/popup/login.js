let loginController = async function() {

    // Arguments for Listly
    let notice_title = await getListlyNotice('title');
    let notice_link = await getListlyNotice('link');
    // let notice_date = await getListlyNotice('created');

    let action;
    // let access_cookie = false;  // disallow cookie for trial
    // let as_table = false;
    let navtab_id = await getPopupState('navtabId');
    let access_cookie = await getPopupState('accessCookie');  // allow cookie for signed-in user
    let as_table = await getPopupState('asTable');

    let free_usage = await getListlyService('free_usage');
    let lightplan_launched = free_usage ? true : false;

    // Show a notice
    logMessage('Notice Title:', notice_title);
    if (notice_title) {
        $('#notice_link').attr('href', notice_link);    // open external link
        $('#notice_title').text(notice_title);
        $('#notice').show();
    } else {
        $('#notice').hide();
    }


    $('#multi-tabs-anon').hide();
    $('#tabs-introduction').hide();
    $('#parts-introduction').hide();

    $('#listly-one-anon').click(function() {
        navtab_id = $(this).attr('id');
		updateTryNavtabView(navtab_id, lightplan_launched);		// Render first
		updatePopupState('navtabId', navtab_id);	// Save later
	});
	  
	$('#listly-tabs-anon').click(function() {
        navtab_id = $(this).attr('id');
        updateTryNavtabView(navtab_id, lightplan_launched);		// Render first
        updatePopupState('navtabId', navtab_id);	// Save later
	});


    $("#login_form").unbind('submit');
    $("#login_form").submit(function(event) {
        event.preventDefault();

        $("#login_button").attr("disabled", true);

        let email = $("input[name='email']").val();
        let password = $("input[name='password']").val();

        let callbackOnSuccess = function() {
            $("#login_button").attr("disabled", false);
        };
        let callbackOnError = function(data) {

            $("#login_button").attr("disabled", false);

            // logMessage('Login Error', data);
            if (data.email !== undefined) {
                // logMessage('wrong E-mail');
                localized_msg = chrome.i18n.getMessage("wrongEmail");
                $('#login-error').text(localized_msg);
            }
            if (data.password !== undefined) {
                // logMessage('wrong Password');
                localized_msg = chrome.i18n.getMessage("wrongPassword");
                $('#login-error').text(localized_msg);
            }
            if (data.unverified !== undefined) {
                localized_msg = chrome.i18n.getMessage("verifyEmail");
                $('#login-error').html(localized_msg);
            }
            if (data.non_field_errors !== undefined) {
                // logMessage('non_field_errors');
                // logMessage(data);
                localized_msg = chrome.i18n.getMessage("unableLogIn");
                $('#login-error').text(localized_msg);
            }

            // logMessage(data);

            // if (data.error == "invalid password." || $("input[name='password']").val().length == 0 ) {
            // 	$("#password-field").css({"padding-right": ($("#password-error").width() + 20) + "px"});
            //    		$("#password-error").show();
            // } else if (data.error == "invalid email." ||
            // 	data.error == "You have to confirm your email address before continuing." ||
            // 	data.error == "You need to sign in or sign up before continuing.") {
            // 	$("#email-field").css({"padding-right": ($("#email-error").width() + 18) + "px"});
            //       	$("#email-error").show();
            // }
        }

        logIn(email, password, callbackOnSuccess, callbackOnError);
    });




    // Data Selector Clicked
    $("#try-listly").unbind('click');
    $("#try-listly").click(function(event) {

        event.preventDefault();
        action = 'ListlyWhole';
        Listly(action, access_cookie, as_table);    // action = getEntireHTML

        // // Track Event
        // ga('send', 'event', 'try_chrome', 'click', 'try_btn');
    });

    // Data Selector Clicked
    $("#try-listly-part").unbind('click');
    $("#try-listly-part").click(function(event) {

        event.preventDefault();
        action = 'ListlyPart';
        Listly(action, access_cookie, as_table);

        // // Track Event
        // ga('send', 'event', 'try_chrome', 'click', 'try-part_btn');
    });

    $("#try-listly-all-tabs").unbind('click');
	$("#try-listly-all-tabs").click(function(event) {
		// listlyAllTabs();

		// event.preventDefault();
		// action = 'getAllTabs';
		// listlyMultiTabs(action, access_cookie, as_table);

		// // Track Event
        // ga('send', 'event', 'regular_chrome', 'click', 'listly_btn');
	});

	$("#try-listly-part-tabs").unbind('click');
	$("#try-listly-part-tabs").click(function(event) {
		// listlyAllTabs();

		event.preventDefault();
		// action = 'getPartTabs';
		// listlyMultiTabs(action, access_cookie, as_table);

        $("#email-field").focus();
        localized_msg = chrome.i18n.getMessage("loginRequired");
        $('#login-error').text(localized_msg);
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



    // When Table-like Clicked (signed out)
	// When Access-cookie Clicked (signed out)
    $("#try-table-toggle input, #try-access-cookie input").click(function(event) {
		event.preventDefault();
        $("#email-field").focus();
        localized_msg = chrome.i18n.getMessage("loginRequired");
        $('#login-error').text(localized_msg);
	});

	// $("#access-cookie input").change(function () {
    //     access_cookie = !access_cookie;
	// 	updateTryAccessCookieView(access_cookie);
	// 	updatePopupState('accessCookie', access_cookie);
	// });


	// // Go Chrome Review page
	// $("#review-button").unbind('click');
	// $("#review-button").click(function(event) {
	// 	event.preventDefault();
	// 	goRating();
	// });



    $("#create_account").unbind('click');
    $("#create_account").click(function() {
        // trackEvent('Sign Up', 'Create Account');
        createAccount();
    });

    $("#forgot_password").unbind('click');
    $("#forgot_password").click(function() {
        forgotPassword();
    });

    $("#email-field").off("focus input click");
    $("#email-field").on("focus input click", function() {
        resetForm();
    });

    $("#password-field").off("focus input click");
    $("#password-field").on("focus input click", function() {
        resetForm();
    });

    showTryUserDetail(navtab_id, access_cookie, as_table, lightplan_launched);
}


function showTryUserDetail(navtab_id, access_cookie, as_table, lightplan_launched) {
    logMessage('showTryUserDetail', navtab_id, access_cookie, as_table);

    // Render Popup View
    updateTryNavtabView(navtab_id, lightplan_launched);
    updateTryAsTableView(as_table);
    updateTryAccessCookieView(access_cookie);
}


function resetForm() {
    $("#email-field").css({ "padding-right": "20px" });
    $("#password-field").css({ "padding-right": "20px" });
    $('#login-error').html("");
}


function updateTryNavtabView(navtab_id, lightplan_launched) {
    let usage = $('#usage');
    let available = $('#available');

	// By navTab
	if (navtab_id == 'listly-tabs-anon') {
        $("#listly-one-anon").prop("checked", false);
		$("#listly-tabs-anon").prop("checked", true);
		$('#try-listly-part-tabs').addClass('tabs-selected');
        $("label[for='listly-tabs-anon']").removeClass("hovertext");
		$("label[for='listly-tabs-anon']").addClass("icon-selected");

		$('#one-tabs-anon').hide();
        $('#multi-tabs-anon').show();

        $('#try-access-cookie-left').hide();
        $('#try-access-cookie').hide();
        resetForm();
        $("#parts-introduction").hide();
        $('#tabs-introduction').show();

        usage.attr('href', 'https://listly.io/signup');
        if (lightplan_launched) {
            const available_txt = chrome.i18n.getMessage('needUpgrade');
            available.html(available_txt);
        } else {
            const available_txt = chrome.i18n.getMessage('availableTryforfree');
            available.html(available_txt);
        }

	} else {
        $("#listly-one-anon").prop("checked", true);
		$("#listly-tabs-anon").prop("checked", false);
		$('#try-listly-part-tabs').removeClass('tabs-selected');
		$("label[for='listly-tabs-anon']").addClass("hovertext");
		$("label[for='listly-tabs-anon']").removeClass("icon-selected");

		$('#one-tabs-anon').show();
		$('#multi-tabs-anon').hide();

        $('#try-access-cookie-left').show();
        $('#try-access-cookie').show();
        resetForm();
        $("#parts-introduction").show();
        $('#tabs-introduction').hide();

        if (lightplan_launched) {
            usage.attr('href', 'https://listly.io/pricing');
            const available_txt = chrome.i18n.getMessage('availableFreeUsage');
            available.html(available_txt);
        } else {
            const available_txt = chrome.i18n.getMessage('availableTryforfree');
            available.html(available_txt);
        }
	}
}

function updateTryAsTableView(as_table) {
	// By asTable
    if (as_table) {
        $("#try-table-toggle input").prop("checked", true);
        $("#try-table-toggle span.toggle-label").addClass("table-on");
        $("#try-table-toggle-left span.toggle-label").addClass("table-on");
        $("button#try-listly").addClass("table-on");
        $("button#try-listly-part").addClass("table-on");
        $("button#try-listly-all-tabs").addClass("table-on");
        $("button#try-listly-part-tabs").addClass("table-on");
    } else {
        $("#try-table-toggle input").prop("checked", false);
        $("#try-table-toggle span.toggle-label").removeClass("table-on");
        $("#try-table-toggle-left span.toggle-label").removeClass("table-on");
        $("button#try-listly").removeClass("table-on");
        $("button#try-listly-part").removeClass("table-on");
        $("button#try-listly-all-tabs").removeClass("table-on");
        $("button#try-listly-part-tabs").removeClass("table-on");
    }
}

function updateTryAccessCookieView(access_cookie) {
	// By accessCookie
    // if (access_cookie) {
    //     $("#access-cookie span.toggle-label").addClass("table-on");
    //     $("#try-access-cookie-left span.toggle-label").addClass("table-on");
    // } else {
    //     $("#access-cookie span.toggle-label").removeClass("table-on");
    //     $("#try-access-cookie-left span.toggle-label").removeClass("table-on");
    // }
}
