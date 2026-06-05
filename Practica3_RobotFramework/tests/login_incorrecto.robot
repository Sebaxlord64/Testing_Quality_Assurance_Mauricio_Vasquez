*** Settings ***

Library      SeleniumLibrary

Resource     ../variables/variables.robot
Resource     ../keywords/keywords.robot

Test Setup       Abrir Navegador    ${URL}/login    ${BROWSER}
Test Teardown    Cerrar Navegador

*** Test Cases ***

Login Incorrecto

    Input Text
    ...    name=email
    ...    ${EMAIL_INVALIDO}

    Input Password
    ...    name=password
    ...    ${PASSWORD_INVALIDO}

    Click Button
    ...    xpath=//button[@data-qa='login-button']

    Page Should Contain
    ...    Your email or password is incorrect!

    Page Should Contain Element
    ...    xpath=//p[contains(text(),'incorrect')]

    Captura Evidencia
    ...    login_incorrecto