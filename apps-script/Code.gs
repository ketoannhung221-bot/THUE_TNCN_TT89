function doGet(){return HtmlService.createTemplateFromFile('Index').evaluate().setTitle('THUẾ TNCN 2026 | HCSN Control Center').addMetaTag('viewport','width=device-width, initial-scale=1');}
function include(name){return HtmlService.createHtmlOutputFromFile(name).getContent();}
