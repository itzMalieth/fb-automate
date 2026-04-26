window.findAll = function(tag, attr, target=document){
    return Array.from(target.getElementsByTagName(tag)).filter(function (item){
        var keys = Object.keys(attr);
        for(let i=0; i<keys.length; i++){
            if(item.getAttribute(keys[i])==attr[keys[i]] || item[keys[i]]==attr[keys[i]]){
                return true;
            }
        }
    });
}
window.getText = function(item){
    return (item.innerText || item.textContent || '').trim();
}
window.clickClosest = function(item){
    var target = item;
    while(target){
        if(
            target.tagName=='BUTTON' ||
            target.tagName=='A' ||
            target.getAttribute('role')=='button' ||
            target.getAttribute('tabindex')=='0'
        ){
            target.click();
            return true;
        }
        target = target.parentElement;
    }
    item.click();
    return true;
}
window.getDialogs = function(){
    return Array.from(document.getElementsByTagName('div')).filter(function (item){
        if(item.getAttribute('role')=='dialog'){
            return true;
        }
    });
}
window.clickShareBtn = function(){
    var clicked = false;
    var dialogs = window.getDialogs();
    Array.from(dialogs[dialogs.length-1].getElementsByTagName('span')).filter(function (item){
        if(item.getAttribute('data-ad-rendering-role')=='share_button'){
            item.click();
            clicked = true;
        }
    })
    return clicked;
}
window.clickGroupBtn = function(){
    var clicked = false;
    var dialogs = window.getDialogs();
    Array.from(dialogs[dialogs.length-1].getElementsByTagName('span')).filter(function (item){
        if(item.innerHTML=='Group'){
            item.click();
            clicked = true;
        }
    })
    return clicked;
}
window.focusSearch = function(){
    var clicked = false;
    var dialogs = window.getDialogs();
    Array.from(dialogs[dialogs.length-1].getElementsByTagName('input')).filter(function (item){
        if(item.getAttribute('placeholder')=='Search for groups'){
            item.focus();
            clicked = true;
        }
    })
    return clicked;
}
window.selectGroup = function(link){
    var dialogs = window.getDialogs();
    var groups = dialogs.map(function (item){
        return Array.from(item.getElementsByTagName('div')).filter(function (item){
            if(item.getAttribute('role')=='listitem' && item.getAttribute('data-visualcompletion')=='ignore-dynamic'){
                return true;
            }
        });
    }).filter(function (item){return item.length>0});
    try{
        if(groups[0][0].getElementsByTagName('a')[0].href.split('?')[0].split('/')[4]==link.split('/')[4]){
            groups[0][0].getElementsByTagName('div')[0].click();
            return true;
        }
    }
    catch(e){}
    return false;
}
window.clickPostBtn = function(){
    var scopes = window.getDialogs();
    if(scopes.length==0){
        scopes = [document];
    }
    for(let i=scopes.length-1; i>=0; i--){
        var buttons = Array.from(scopes[i].querySelectorAll('div, span, button'));
        for(let j=buttons.length-1; j>=0; j--){
            var item = buttons[j];
            var text = window.getText(item);
            if(text=='Post' || item.getAttribute('aria-label')=='Post'){
                if(window.clickClosest(item)){
                    return true;
                }
            }
        }
    }
    return false;
}
window.clickCreatePost = function(){
    var triggers = Array.from(document.querySelectorAll('div, span, a, button')).filter(function (item){
        var text = window.getText(item);
        var aria = item.getAttribute('aria-label');
        return (
            text=="What's on your mind?" ||
            text.indexOf("What's on your mind")===0 ||
            aria=="Create a post" ||
            aria=="What's on your mind?"
        );
    });
    for(let i=triggers.length-1; i>=0; i--){
        if(window.clickClosest(triggers[i])){
            return true;
        }
    }
    return false;
}
window.focusPostEditor = function(){
    var scopes = window.getDialogs();
    if(scopes.length==0){
        scopes = [document];
    }
    for(let i=scopes.length-1; i>=0; i--){
        var textboxes = Array.from(scopes[i].querySelectorAll('[role="textbox"], div[contenteditable="true"], textarea'));
        for(let j=textboxes.length-1; j>=0; j--){
            var item = textboxes[j];
            if(item.getAttribute('aria-hidden')=='true'){
                continue;
            }
            item.focus();
            item.click();
            return true;
        }
    }
    return false;
}
window.clickSubmitPost = function(){
    var scopes = window.getDialogs();
    if(scopes.length==0){
        scopes = [document];
    }
    for(let i=scopes.length-1; i>=0; i--){
        var buttons = Array.from(scopes[i].querySelectorAll('div, span, button'));
        for(let j=buttons.length-1; j>=0; j--){
            var item = buttons[j];
            if(window.getText(item)=='Post' || item.getAttribute('aria-label')=='Post'){
                if(window.clickClosest(item)){
                    return true;
                }
            }
        }
    }
    return false;
}
window.clickAddPhotoBtn = function(){
    var scopes = window.getDialogs();
    if(scopes.length==0){
        scopes = [document];
    }
    for(let i=scopes.length-1; i>=0; i--){
        var items = Array.from(scopes[i].querySelectorAll('div, span, i'));
        for(let j=items.length-1; j>=0; j--){
            var item = items[j];
            var aria = item.getAttribute('aria-label');
            var text = window.getText(item);
            if(aria=='Photo/video' || text=='Photo/video' || aria=='Add photos/videos'){
                if(window.clickClosest(item)){
                    return true;
                }
            }
        }
    }
    return false;
}
window.findFileInput = function(){
    var inputs = Array.from(document.querySelectorAll('input[type="file"]'));
    for(let i=inputs.length-1; i>=0; i--){
        var item = inputs[i];
        if(item.getAttribute('accept') && item.getAttribute('accept').indexOf('image')!=-1){
             return item;
        }
    }
    // Fallback to any file input if specific one not found
    return inputs[inputs.length-1];
}
window.clickNextBtn = function(){
    var scopes = window.getDialogs();
    if(scopes.length==0){
        scopes = [document];
    }
    for(let i=scopes.length-1; i>=0; i--){
        var buttons = Array.from(scopes[i].querySelectorAll('div, span, button'));
        for(let j=buttons.length-1; j>=0; j--){
            var item = buttons[j];
            var text = window.getText(item);
            if(text=='Next' || item.getAttribute('aria-label')=='Next'){
                if(window.clickClosest(item)){
                    return true;
                }
            }
        }
    }
    return false;
}
window.isPostWindowClosed = function(){
    var dialogs = window.getDialogs();
    // If no dialogs are found, it means the post creation window is closed
    return dialogs.length == 0;
}

window.removePostAttachment = function(){
    var scopes = window.getDialogs();
    if(scopes.length==0){
        scopes = [document];
    }
    var removed = false;
    for(let i=scopes.length-1; i>=0; i--){
        var buttons = Array.from(scopes[i].querySelectorAll('div[aria-label="Remove Post Attachment"], div[aria-label="Remove attachment"], button[aria-label="Remove Post Attachment"]'));
        for(let j=0; j<buttons.length; j++){
            buttons[j].click();
            removed = true;
        }
    }
    return removed;
}

window.removeLinkPreview = function(){
    var scopes = window.getDialogs();
    if(scopes.length==0){
        scopes = [document];
    }
    var removed = false;
    for(let i=scopes.length-1; i>=0; i--){
        // Facebook link previews often have a "Remove" or close button
        var buttons = Array.from(scopes[i].querySelectorAll('div[aria-label="Remove"], div[aria-label="Close"], i[class*="close"], div[role="button"][aria-label*="Remove"]'));
        for(let j=buttons.length-1; j>=0; j--){
            var item = buttons[j];
            // We want to avoid closing the whole dialog, so we look for buttons inside the preview area
            // Usually, the remove button for a preview is nested deep or has specific parents
            if(item.getAttribute('aria-label')=='Remove' || item.getAttribute('aria-label')=='Close'){
                item.click();
                removed = true;
            }
        }
    }
    return removed;
}
