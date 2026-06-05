*** Settings ***

Library      SeleniumLibrary

Resource     ../variables/variables.robot
Resource     ../keywords/keywords.robot

Test Setup       Abrir Navegador    ${URL}/products    ${BROWSER}
Test Teardown    Cerrar Navegador

*** Test Cases ***

Busqueda Productos

    Input Text
    ...    id=search_product
    ...    ${PRODUCTO}

    Click Button
    ...    id=submit_search

    Wait Until Page Contains Element
    ...    id=search_product
    ...    10s

    Page Should Contain
    ...    ${PRODUCTO}

    Page Should Contain Element
    ...    id=submit_search

    Captura Evidencia
    ...    busqueda_productos