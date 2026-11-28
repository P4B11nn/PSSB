from Scanner import Scanner
from TokenTypes import TokenType


def clasificar_token(token) -> str:
    if token.is_eof():
        return "FIN DE ARCHIVO (EOF)"
    if token.is_type(TokenType.NUEVA_LINEA):
        return "SALTO DE LÍNEA"

    # Palabras clave de cierre
    if token.is_endif():
        return "CIERRE DE ESTRUCTURA: fin_si"
    if token.is_endwhile():
        return "CIERRE DE ESTRUCTURA: fin_mientras"
    if token.is_endfor():
        return "CIERRE DE ESTRUCTURA: fin_para"
    if token.is_endrepeat():
        return "CIERRE DE ESTRUCTURA: fin_repetir"

    # Palabras clave de apertura / generales
    if token.is_keyword():
        return f"PALABRA CLAVE ({token.value})"

    # Operadores aritméticos
    if token.is_arithmetic_operator():
        detalle = {
            token.is_plus(): "SUMA (+)",
            token.is_minus(): "RESTA (-)",
            token.is_star(): "MULTIPLICACIÓN (*)",
            token.is_slash(): "DIVISIÓN (/)",
            token.is_modulo(): "MÓDULO (%)",
        }.get(True, "ARITMÉTICO")
        return f"OPERADOR ARITMÉTICO -> {detalle}"

    if token.is_assign():
        return "OPERADOR DE ASIGNACIÓN (=)"

    # Operadores de comparación
    if token.is_comparison_operator():
        detalle = {
            token.is_equal_equal(): "IGUAL (==)",
            token.is_not_equal(): "DIFERENTE (!=)",
            token.is_less_than(): "MENOR (<)",
            token.is_greater_than(): "MAYOR (>)",
            token.is_less_equal(): "MENOR O IGUAL (<=)",
            token.is_greater_equal(): "MAYOR O IGUAL (>=)",
        }.get(True, "COMPARACIÓN")
        return f"OPERADOR DE COMPARACIÓN -> {detalle}"

    # Operadores lógicos
    if token.is_logical_operator():
        detalle = {
            token.is_and(): "AND LÓGICO (y)",
            token.is_or(): "OR LÓGICO (o)",
            token.is_not(): "NOT LÓGICO (!)",
        }.get(True, "LÓGICO")
        return f"OPERADOR LÓGICO -> {detalle}"

    # Delimitadores
    if token.is_delimiter():
        detalle = {
            token.is_comma(): "COMA (,)",
            token.is_dot(): "PUNTO (.)",
            token.is_semicolon(): "PUNTO Y COMA (;)",
            token.is_colon(): "DOS PUNTOS (:)",
        }.get(True, "DELIMITADOR")
        return f"DELIMITADOR -> {detalle}"

    # Agrupación
    if token.is_grouping():
        detalle = {
            token.is_left_paren(): "PARÉNTESIS IZQ '('",
            token.is_right_paren(): "PARÉNTESIS DER ')'",
            token.is_left_brace(): "LLAVE IZQ '{'",
            token.is_right_brace(): "LLAVE DER '}'",
            token.is_left_bracket(): "CORCHETE IZQ '['",
            token.is_right_bracket(): "CORCHETE DER ']'",
        }.get(True, "AGRUPACIÓN")
        return f"AGRUPACIÓN -> {detalle}"

    # Otros literales e instrucciones
    if token.is_sentence():
        return "INSTRUCCIÓN TURTLE"
    if token.is_color():
        return "COLOR"
    if token.is_direction():
        return "DIRECCIÓN"
    if token.is_numeric():
        return "NÚMERO"
    if token.is_string():
        return "CADENA"
    if token.is_boolean():
        return "BOOLEANO"
    if token.is_identifier():
        return "IDENTIFICADOR"

    return "OTRO"


def verificar_metodos_token(tokens) -> bool:
    """Verifica cada método auxiliar requerido."""
    pruebas = [
        # Operadores aritméticos
        ("Operador suma (+)", any(t.is_plus() for t in tokens)),
        ("Operador resta (-)", any(t.is_minus() for t in tokens)),
        ("Operador multiplicación (*)", any(t.is_star() for t in tokens)),
        ("Operador división (/)", any(t.is_slash() for t in tokens)),
        ("Operador módulo (%)", any(t.is_modulo() for t in tokens)),
        # Operadores de comparación
        ("Operador igual (==)", any(t.is_equal_equal() for t in tokens)),
        ("Operador diferente (!=)", any(t.is_not_equal() for t in tokens)),
        ("Operador menor (<)", any(t.is_less_than() for t in tokens)),
        ("Operador mayor (>)", any(t.is_greater_than() for t in tokens)),
        ("Operador menor o igual (<=)", any(t.is_less_equal() for t in tokens)),
        ("Operador mayor o igual (>=)", any(t.is_greater_equal() for t in tokens)),
        # Operadores lógicos
        ("Operador lógico AND (y)", any(t.is_and() for t in tokens)),
        ("Operador lógico OR (o)", any(t.is_or() for t in tokens)),
        ("Operador lógico NOT (!)", any(t.is_not() for t in tokens)),
        # Símbolos de agrupación y delimitadores
        ("Paréntesis izquierdo '('", any(t.is_left_paren() for t in tokens)),
        ("Paréntesis derecho ')'", any(t.is_right_paren() for t in tokens)),
        ("Llave izquierda '{'", any(t.is_left_brace() for t in tokens)),
        ("Llave derecha '}'", any(t.is_right_brace() for t in tokens)),
        ("Corchete izquierdo '['", any(t.is_left_bracket() for t in tokens)),
        ("Corchete derecho ']'", any(t.is_right_bracket() for t in tokens)),
        ("Coma (,)", any(t.is_comma() for t in tokens)),
        ("Punto (.)", any(t.is_dot() for t in tokens)),
        ("Punto y coma (;)", any(t.is_semicolon() for t in tokens)),
        ("Dos puntos (:)", any(t.is_colon() for t in tokens)),
        # Palabras clave de cierre
        ("Cierre fin_si", any(t.is_endif() for t in tokens)),
        ("Cierre fin_mientras", any(t.is_endwhile() for t in tokens)),
        ("Cierre fin_para", any(t.is_endfor() for t in tokens)),
        ("Cierre fin_repetir", any(t.is_endrepeat() for t in tokens)),
    ]

    print("\n=== VERIFICACIÓN DE MÉTODOS AUXILIARES DE TOKEN ===\n")
    aprobadas = 0
    for nombre, resultado in pruebas:
        estado = "OK" if resultado else "FALLO"
        if resultado:
            aprobadas += 1
        print(f"[{estado:<5}] {nombre}")

    print(f"\nResultado: {aprobadas}/{len(pruebas)} validaciones aprobadas.")
    return aprobadas == len(pruebas)


def ejecutar_pruebas():
    codigo_fuente = """
    funcion dibujar_figura(lados, longitud): {
        lista_colores = [rojo, azul];
        paso = (10 + 5 - 2) * 3 / 2 % 4;
        datos.valor = 100;

        si lados == 4 y longitud != 0 o !falso entonces
            color_lapiz(rojo)
            avanzar(longitud)
        sino
            si lados < 3 o lados > 10 o lados <= 2 o lados >= 12 entonces
                derecha(90)
            fin_si
        fin_si

        mientras paso > 0
            paso = paso - 1
        fin_mientras

        para i = 0; i < 4; i = i + 1
            avanzar(50)
        fin_para

        repetir 2
            izquierda(45)
        fin_repetir
    }
    """

    scanner = Scanner(codigo_fuente)
    try:
        tokens = scanner.scan_tokens()

        print("=== RESULTADO DEL ANÁLISIS LÉXICO ===\n")
        for token in tokens:
            if not token.is_type(TokenType.NUEVA_LINEA):
                print(f"{str(token):<52} | {clasificar_token(token)}")

        if verificar_metodos_token(tokens):
            print("\nIntegración completada sin errores léxicos.")
    except Exception as e:
        print(f"\nError léxico detectado: {e}")


if __name__ == "__main__":
    ejecutar_pruebas()