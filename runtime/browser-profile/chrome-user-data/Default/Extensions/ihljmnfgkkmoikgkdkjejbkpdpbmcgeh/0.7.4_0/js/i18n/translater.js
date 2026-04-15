document.documentElement.style.visibility = 'hidden';
document.addEventListener('DOMContentLoaded', () => {
    const content = document.body.innerHTML;
    document.body.innerHTML = translate_msg(content);
    document.documentElement.style.visibility = 'visible';
});