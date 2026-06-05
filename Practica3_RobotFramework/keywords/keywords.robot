*** Settings ***

Library    SeleniumLibrary

*** Keywords ***

Abrir Navegador
    [Arguments]    ${url}    ${browser}
    Open Browser    ${url}    ${browser}
    Maximize Browser Window

Cerrar Navegador
    Close Browser

Captura Evidencia
    [Arguments]    ${nombre}
    Capture Page Screenshot    screenshots/${nombre}.png