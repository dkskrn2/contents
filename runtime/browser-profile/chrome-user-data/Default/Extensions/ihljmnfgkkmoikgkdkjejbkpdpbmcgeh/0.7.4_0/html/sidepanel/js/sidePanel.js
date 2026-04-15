$(document).ready(function() {
    $('.close-selection').click(function() {
        $(this).closest('.list-group-item ').remove();
    });
});

