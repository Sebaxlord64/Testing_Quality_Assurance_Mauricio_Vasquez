*** Settings ***

Library      SeleniumLibrary

Resource     ../variables/variables.robot
Resource     ../keywords/keywords.robot

Test Setup       Abrir Navegador    ${URL}/contact_us    ${BROWSER}
Test Teardown    Cerrar Navegador

*** Test Cases ***

Formulario Contact Us

    Wait Until Element Is Visible
    ...    name=name
    ...    10s

    Input Text
    ...    name=name
    ...    ${NOMBRE}

    Input Text
    ...    name=email
    ...    ${EMAIL}

    Input Text
    ...    name=subject
    ...    ${ASUNTO}

    Input Text
    ...    id=message
    ...    ${MENSAJE}

    Page Should Contain Element
    ...    name=name

    Page Should Contain Element
    ...    id=message

    Captura Evidencia
    ...    contact_us