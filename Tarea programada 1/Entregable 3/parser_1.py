# ------------------------------------------------------------
 # calclex.py
 #
 # tokenizer for a simple expression evaluator for
 # numbers and +,-,*,/
 # ------------------------------------------------------------
import lexer
import ply.lex as lex
import ply.yacc as yacc
from lexer import tokens

lexer = lex.lex(module=lexer)
#Read file

with open('mplus.xml','r', encoding="utf-8") as f:
     lines=f.read()
#print(lines)
# Test it out
data = lines
 
# Give the lexer some input
lexer.input(data)
 
#parsing rules
def p_archivo(p):
     '''archivo : header body
        header : tag_xml tag_doctype
        tag_xml : XML_OPEN_TAG version_a encoding_a XML_CLOSE_TAG
        tag_doctype : DOCTYPE_OPEN_TAG STRING STRING URL SLASH_CLOSE_TAG
        body : health_topics_full_tag_open health_topic health_topics_full_tag_close
        health_topics_full_tag_open : HEADER_OPEN_TAG total_a date_generated_a SLASH_CLOSE_TAG
        health_topics_full_tag_close : HEADER_CLOSE_TAG
        health_topic : health_topic HEALTH_TOPIC_OPEN_TAG meta_desc_a title_a url_a id_a language_a date_created_a SLASH_CLOSE_TAG health_topic_content HEALTH_TOPIC_CLOSE_TAG
        | NONE
        health_topic_content : also_called full_summary group language_mapped_topic see_reference mesh_heading related_topic see_reference other_language related_topic see_reference primary_institute related_topic see_reference site 
        also_called : also_called ALSO_CALLED_TAG string ALSO_CALLED_END_TAG
        | NONE
        full_summary : FULL_SUMMARY_TAG full_summary_content FULL_SUMMARY_END_TAG
        language_mapped_topic : LANGUAGE_MAPPED_TOPIC_OPEN_TAG url_a id_a language_a SLASH_CLOSE_TAG string LANGUAGE_MAPPED_TOPIC_CLOSE_TAG
        | NONE
        group : group GROUP_OPEN_TAG url_a id_a SLASH_CLOSE_TAG STRING GROUP_CLOSE_TAG 
        | NONE
        see_reference : see_reference SEE_REFERENCE_OPEN_TAG string SEE_REFERENCE_CLOSE_TAG 
        | NONE
        mesh_heading : mesh_heading MESH_HEADING_OPEN_TAG DESCRIPTOR_OPEN_TAG id_a SLASH_CLOSE_TAG STRING DESCRIPTOR_CLOSE_TAG qualifier_tag_complete_optional MESH_HEADING_CLOSE_TAG
        | NONE
        related_topic : related_topic RELATED_TOPIC_OPEN_TAG url_a id_a SLASH_CLOSE_TAG string RELATED_TOPIC_CLOSE_TAG
        | NONE
        other_language : other_language OTHER_LANGUAGE_OPEN_TAG vernacular_name_a url_a SLASH_CLOSE_TAG language_or_string OTHER_LANGUAGE_CLOSE_TAG
        | NONE
        primary_institute : primary_institute PRIMARY_INSTITUTE_OPEN_TAG url_a SLASH_CLOSE_TAG STRING PRIMARY_INSTITUTE_CLOSE_TAG
        | NONE
        site : site SITE_OPEN_TAG title_a url_a language_mapped_url_a SLASH_CLOSE_TAG information_category_tag organization_tag standard_desc_tag SITE_CLOSE_TAG
        | NONE
        information_category_tag : information_category_tag INFORMATION_CATEGORY_OPEN_TAG STRING INFORMATION_CATEGORY_CLOSE_TAG
        | NONE
        organization_tag : organization_tag ORGANIZATION_OPEN_TAG STRING ORGANIZATION_CLOSE_TAG
        | NONE
        standard_desc_tag : standard_desc_tag STANDARD_DESCRIPTION_OPEN_TAG STRING STANDARD_DESCRIPTION_CLOSE_TAG
        | NONE'''

#TODO: IMG, TABLE, COMMENT, 

#Revisar el orden del health topic content, porque no siempre sigue el mismo orden
def p_full_summary_content(p): #TODO cambiar STRING por table y crear nueva funcion
                              #DEBIDO A UN ERROR, EL UL TAMBIEN PUEDE PERMITIR QUE NO HAYA CIERRE DE UL
     '''full_summary_content : p_tag_open full_summary_content P_CLOSE_TAG full_summary_content
     | a_tag_with_href full_summary_content A_CLOSE_TAG full_summary_content
     | table_tag table full_summary_content
     | topic_tag full_summary_content TOPIC_CLOSE_TAG
     | topic_upper_tag full_summary_content
     | img_tag_open full_summary_content
     | descriptor_tag full_summary_content DESCRIPTOR_CLOSE_TAG full_summary_content
     | style_tag full_summary_content STYLE_CLOSE_TAG full_summary_content
     | qualifier_tag full_summary_content QUALIFIER_CLOSE_TAG full_summary_content
     | UL_OPEN_TAG full_summary_content UL_CLOSE_TAG full_summary_content
     | UL_OPEN_TAG full_summary_content 
     | STRONG_OPEN_TAG full_summary_content STRONG_CLOSE_TAG full_summary_content
     | I_OPEN_TAG full_summary_content I_CLOSE_TAG full_summary_content
     | LI_OPEN_TAG full_summary_content LI_CLOSE_TAG full_summary_content
     | H4_OPEN_TAG full_summary_content H4_CLOSE_TAG full_summary_content
     | H3_OPEN_TAG full_summary_content H3_CLOSE_TAG full_summary_content
     | H2_OPEN_TAG full_summary_content H2_CLOSE_TAG full_summary_content
     | EM_OPEN_TAG full_summary_content EM_CLOSE_TAG full_summary_content
     | B_OPEN_TAG full_summary_content B_CLOSE_TAG full_summary_content
     | BR_CLOSE_TAG full_summary_content
     | COMMENT_OPEN_TAG string SLASH_CLOSE_TAG full_summary_content
     | string full_summary_content
     | string
     | NUMBER full_summary_content
     | NUMBER
     | DECNUMBER full_summary_content
     | DECNUMBER
     | NONE'''

def p_table(p): #TODO create new function called html tags to put them all there and fix td afterwards
     '''table : table_content TABLE_CLOSE_TAG
     table_content : thead tbody table_content
     | NONE
     tr : TR_OPEN_TAG th th th th TR_CLOSE_TAG
     td : TD_OPEN_TAG full_summary_content TD_CLOSE_TAG td
     | TD_OPEN_TAG A_OPEN_TAG href_a tid_a SLASH_CLOSE_TAG string A_CLOSE_TAG TD_CLOSE_TAG td
     | NONE
     th : TH_OPEN_TAG tag_attributes SLASH_CLOSE_TAG string TH_CLOSE_TAG
     | TH_OPEN_TAG colspan_a SLASH_CLOSE_TAG string TH_CLOSE_TAG
     | TH_OPEN_TAG string TH_CLOSE_TAG
     | NONE 
     thead : THEAD_OPEN_TAG tr THEAD_CLOSE_TAG
     tbody : TBODY_OPEN_TAG tbody_content TBODY_CLOSE_TAG
     tbody_content : TR_OPEN_TAG class_a SLASH_CLOSE_TAG td TR_CLOSE_TAG tbody_content
     | NONE'''

def p_descriptor_tag(p):
     '''descriptor_tag : DESCRIPTOR_OPEN_TAG tag_attributes SLASH_CLOSE_TAG
     | DESCRIPTOR_OPEN_TAG'''

def p_qualifier_tag_complete_optional(p):
     '''qualifier_tag_complete_optional : qualifier_tag full_summary_content QUALIFIER_CLOSE_TAG
     | NONE'''

def p_p_tag_open(p): 
     '''p_tag_open : P_OPEN_TAG tag_attributes SLASH_CLOSE_TAG
     | P_FULL_OPEN_TAG
     | P_OPEN_TAG'''

def p_img_tag_open(p): 
     '''img_tag_open : IMG_OPEN_TAG tag_attributes SLASH_CLOSE_TAG
     '''

def p_a_tag_with_href(p): 
     '''a_tag_with_href : A_OPEN_TAG href_a tid_a tag_attributes SLASH_CLOSE_TAG
     | A_OPEN_TAG HREF_A SLASH_CLOSE_TAG''' #TODO

def p_table_tag(p): 
     '''table_tag : TABLE_OPEN_TAG tag_attributes SLASH_CLOSE_TAG
     | TABLE_OPEN_TAG'''

def p_scope_a(p): 
     '''scope_a : SCOPE_A string'''

def p_linktext_a(p): 
     '''linktext_a : LINKTEXT_A string'''

def p_summary_a(p): 
     '''summary_a : SUMMARY_A string '''

def p_qualifier_tag(p): 
     '''qualifier_tag : QUALIFIER_OPEN_TAG tag_attributes SLASH_CLOSE_TAG
     | QUALIFIER_OPEN_TAG
     | NONE'''

def p_style_tag(p): 
     '''style_tag : STYLE_OPEN_TAG tag_attributes SLASH_CLOSE_TAG
     | STYLE_OPEN_TAG'''

def p_topic_tag(p): 
     '''topic_tag : TOPIC_OPEN_TAG tag_attributes SLASH_CLOSE_TAG
     | TOPIC_OPEN_TAG'''
     
def p_topic_upper_tag(p): 
     '''topic_upper_tag : TOPIC_UPPERCASE_OPEN_TAG tag_attributes SLASH_CLOSE_TAG
     | TOPIC_UPPERCASE_OPEN_TAG'''

def p_tag_attributes(p): #TODO
     '''tag_attributes : string tag_attributes
     | class_a tag_attributes
     | id_a tag_attributes
     | version_a tag_attributes
     | border_a tag_attributes
     | colspan_a tag_attributes
     | width_a tag_attributes
     | scope_a tag_attributes
     | summary_a tag_attributes
     | linktext_a tag_attributes
     | src_a tag_attributes
     | alt_a tag_attributes
     | style_a tag_attributes
     | target_a tag_attributes
     | aria_a tag_attributes
     | type_a tag_attributes
     | NONE'''

def p_class_a(p) : 
     '''class_a : CLASS_A string
     | CLASS_A NONE'''

def p_src_a(p) : 
     '''src_a : SRC_A URL
     | src_a NONE'''

def p_alt_a(p) : 
     '''alt_a : ALT_A string
     '''
def p_version_a(p):
     '''version_a : VERSION_A DECNUMBER 
     | NONE'''

def p_border_a(p):
     '''border_a : BORDER_A NUMBER '''
     
def p_colspan_a(p):
     '''colspan_a : COLSPAN_A NUMBER '''
     
def p_width_a(p):
     '''width_a : WIDTH_A NUMBER '''
     
def p_encoding_a(p):
     '''encoding_a : ENCODING_A string 
     | NONE'''
def p_total_a(p):
     '''total_a : TOTAL_A NUMBER 
     | NONE '''
def p_href_a(p):
     '''href_a : HREF_A URL
     | HREF_A STRING 
     | NONE '''
def p_date_generated_a(p):
     '''date_generated_a : DATE_GENERATED_A DATE TIME 
     | NONE'''
def p_meta_desc_a(p):
     '''meta_desc_a : META_DESC_A STRING
     | NONE'''
def p_title_a(p):
     '''title_a : TITLE_A STRING
     | TITLE_A NUMBER STRING
     | NONE'''
def p_url_a(p):
     '''url_a : URL_A URL 
     | NONE'''

def p_id_a(p):
     '''id_a : ID_A NUMBER
     | ID_A STRING
     | NONE'''

def p_target_a(p):
     '''target_a : TARGET_A STRING
     | TARGET_A NONE'''

def p_style_a(p):
     '''style_a : STYLE_A STRING
     | STYLE_A NONE'''
def p_type_a(p):
     '''type_a : TYPE_A STRING
     | TYPE_A NONE'''

def p_aria_a(p):
     '''aria_a : ARIA_A STRING
     | ARIA_A NONE'''

def p_language_a(p):
     '''language_a : LANGUAGE_A LANGUAGE
     | NONE'''
def p_language_or_string(p):
     '''language_or_string : STRING
     | LANGUAGE
     | NONE'''
def p_date_created_a(p):
     '''date_created_a : DATE_CREATED_A DATE 
     | NONE'''
def p_tid_a(p):
     '''tid_a : TID_A NUMBER 
     | NONE'''

def p_vernacular_name_a(p):
     '''vernacular_name_a : VERNACULAR_NAME_A LANGUAGE
     | VERNACULAR_NAME_A STRING
     | NONE'''
def p_language_mapped_url_a(p):
     '''language_mapped_url_a : LANGUAGE_MAPPED_URL_A URL
     | NONE'''

def p_string(p):
     '''string : STRING string
     | NUMBER STRING string
     | STRING NUMBER string
     | NONE'''

def p_NONE(p):
    '''NONE :'''
    pass  # Regla auxiliar para manejar la ausencia de tokens

def p_error(p):
    if p:
        print(p.value)
        pos = find_position(p.lexer, p)
        print(f"Error de análisis en el token '{p.value}' en la posición {pos}.")
        context = extract_context(p.lexer, pos)
        print(f"Cadena de entrada hasta el error: {context}")
        tokens_before_error = get_tokens_before_error(p.lexer, p)
        print(f"TOKENS ANTERIORES: {tokens_before_error}")
    else:
        print("Error de análisis al final de la entrada.")

def find_position(lexer, token):
    """Devuelve la posición del token en la cadena de entrada."""
    # `lexer` tiene una referencia al contenido completo, pero no la posición exacta
    # Por lo que se hace un recorrido por el contenido para encontrar la posición
    try:
         retval = lexer.lexdata.find(token.value)
    except:
         retval = 0
    return retval

def extract_context(lexer, pos, length=120):
    """Extrae una porción del contenido alrededor de la posición del error."""
    start = max(0, pos - length)
    end = min(len(lexer.lexdata), pos + length)
    return lexer.lexdata[start:end]

def get_tokens_before_error(lexer, error_token):
    """Devuelve una lista de tokens antes del token de error."""
    tokens_before_error = []
    lexer.input(lexer.lexdata)
    for tok in lexer:
        if tok.lexpos >= error_token.lexpos:
            break
        tokens_before_error.append(tok.type)
    return tokens_before_error


parser = yacc.yacc()

# Tokenize
f1=open('outputIllegal.txt','w') 
     
f2=open('output.txt','w')      
while True:
     output=""
     outputIllegal=""
     tok = lexer.token()

     output=output+str(tok)+"\n" #for debugging/extra info imprimimos el token entero
     if not tok: 
          break      # No more input
     #print(tok.value) #prints only string porque eso nos dijo la profe que hicieramos
     f1.write(outputIllegal)
     f2.write(output)

result= parser.parse(data,lexer=lexer)
print(result)
