# ------------------------------------------------------------
 # calclex.py
 #
 # tokenizer for a simple expression evaluator for
 # numbers and +,-,*,/
 # ------------------------------------------------------------
import ply.lex as lex
 

reserved={
     'total':'TOTAL',
     'date-generated':'DATE_GENRATED',
     'version':'VERSION',
     'encoding':'ENCODING',
     'class':'CLASS',
     'href':'HREF',
     'language' : 'LANGUAGE',
     'vernacular-name':'VERNACULAR_NAME',
     'language-mapped-url':'t_LANGUAGE_MAPPED_URL',
     'title':'TITLE',
     'meta-desc':'META_DESC',
     'id':'ID',
     'date-created':'DATE_CREATED',
     'url':'URL_ATTRIBUTE',
     '简体中文' : 'MANDARIN_VERNACULAR', 
     'español' : 'SPANISH_VERNACULAR',
     'English' : 'ENGLISH',
     'Tiếng Việt' : 'VIETNAMESE_VERNACULAR', 
     'हिन्दी' : 'HINDI_VERNACULAR',
     '繁體中文' : 'CANTONESE_VERNACULAR',
     'Chinese, Simplified (Mandarin dialect)' : 'MANDARIN',
     'Chinese, Traditional (Cantonese dialect)' : 'CANTONESE',
     'Hindi' : 'HINDI',
     'Spanish' : 'SPANISH',
     'Vietnamese' : 'VIETNAMESE'
} 
print(reserved)
# List of token names.   This is always required
tokens =[ 
    'DATE',
    'TIME',
    'DOCTYPE_TAG_OPEN',
    'HEADER_TAG_OPEN',
    'HEADER_TAG_CLOSE',
    'HEALTH_TOPIC_TAG_OPEN',
    'HEALTH_TOPIC_TAG_CLOSE',
    'ALSO_CALLED_TAG',
    'ALSO_CALLED_END_TAG',
    'FULL_SUMMARY_TAG',
    'FULL_SUMMARY_END_TAG',
    'P_TAG_OPEN',
    'P_TAG_CLOSE',
    'A_TAG_OPEN',
    'A_TAG_CLOSE',
    'UL_TAG_OPEN',
    'UL_TAG_CLOSE',
    'LI_TAG_OPEN',
    'LI_TAG_CLOSE',
    'TAG_SLASH_CLOSE',
    'DECNUMBER',
    'XML_OPEN_TAG',
    'XML_CLOSE_TAG',
    'GROUP_TAG_OPEN',
    'GROUP_TAG_CLOSE',
    'LANGUAGE_MAPPED_TOPIC_TAG_OPEN',
    'LANGUAGE_MAPPED_TOPIC_TAG_CLOSE',
    'MESH_HEADING_TAG_OPEN',
    'MESH_HEADING_TAG_CLOSE',
    'DESCRIPTOR_TAG_OPEN',
    'DESCRIPTOR_TAG_CLOSE',
    'OTHER_LANGUAGE_TAG_OPEN',
    'OTHER_LANGUAGE_TAG_CLOSE',
    'PRIMARY_INSTITUTE_TAG_OPEN',
    'PRIMARY_INSTITUTE_TAG_CLOSE',
    'SEE_REFERENCE_TAG_OPEN',
    'SEE_REFERENCE_TAG_CLOSE',
    'SITE_TAG_OPEN',
    'SITE_TAG_CLOSE',
    'INFORMATION_CATEGORY_TAG_OPEN',
    'INFORMATION_CATEGORY_TAG_CLOSE',
    'ORGANIZATION_TAG_OPEN',
    'ORGANIZATION_TAG_CLOSE',
    'STANDARD_DESCRIPTION_TAG_OPEN',
    'STANDARD_DESCRIPTION_TAG_CLOSE',
    'RELATED_TOPIC_TAG_OPEN',
    'RELATED_TOPIC_TAG_CLOSE',
    'NUMBER',
    'ASSING',
    'ULR',
    'STRING']+list(reserved.values())



# Regular expression rules for simple tokens
t_ASSING    = r'\='
t_TAG_SLASH_CLOSE= r'\>'
t_HEADER_TAG_OPEN=r'<health-topics+\s'
t_HEADER_TAG_CLOSE=r'</health-topics>'
t_ALSO_CALLED_TAG=r'<also-called>'
t_ALSO_CALLED_END_TAG=r'</also-called>'
t_FULL_SUMMARY_TAG=r'<full-summary>'
t_DOCTYPE_TAG_OPEN=r'\<\!DOCTYPE\s+'
t_FULL_SUMMARY_END_TAG=r'</full-summary>'
t_HEALTH_TOPIC_TAG_OPEN=r'(<health-topic\s)'
t_HEALTH_TOPIC_TAG_CLOSE=r'(</health-topic>)'
t_P_TAG_OPEN=r"(<p>|<p\s)"
t_P_TAG_CLOSE=r'</p>'
t_A_TAG_OPEN=r"(<a>|<a\s)"
t_A_TAG_CLOSE=r'</a>'
t_UL_TAG_OPEN=r'<ul>'
t_UL_TAG_CLOSE=r'</ul>'
t_LI_TAG_OPEN=r'<li>'
t_LI_TAG_CLOSE=r'</li>'
t_XML_OPEN_TAG=r'\<\?xml\s+'
t_XML_CLOSE_TAG=r'\?>'
t_GROUP_TAG_OPEN=r"(<group>|<group\s)"
t_GROUP_TAG_CLOSE=r'</group>'
t_LANGUAGE_MAPPED_TOPIC_TAG_OPEN=r"(<language-mapped-topic>|<language-mapped-topic\s)"
t_LANGUAGE_MAPPED_TOPIC_TAG_CLOSE=r'</language-mapped-topic>'
t_MESH_HEADING_TAG_OPEN=r"(<mesh-heading>|<mesh-heading\s)"
t_MESH_HEADING_TAG_CLOSE=r'</mesh-heading>'
t_DESCRIPTOR_TAG_OPEN=r"(<descriptor>|<descriptor\s)"
t_DESCRIPTOR_TAG_CLOSE=r'</descriptor>'
t_OTHER_LANGUAGE_TAG_OPEN=r"(<other-language>|<other-language\s)"
t_OTHER_LANGUAGE_TAG_CLOSE=r'</other-language>'
t_PRIMARY_INSTITUTE_TAG_OPEN=r"(<primary-institute>|<primary-institute\s)"
t_PRIMARY_INSTITUTE_TAG_CLOSE=r'</primary-institute>'
t_SEE_REFERENCE_TAG_OPEN=r"(<see-reference>|<see-reference\s)"
t_SEE_REFERENCE_TAG_CLOSE=r'</see-reference>'
t_SITE_TAG_OPEN=r"(<site>|<site\s)"
t_SITE_TAG_CLOSE=r'</site>'
t_INFORMATION_CATEGORY_TAG_OPEN=r"(<information-category>|<information-category\s)"
t_INFORMATION_CATEGORY_TAG_CLOSE=r'</information-category>'
t_ORGANIZATION_TAG_OPEN=r"(<organization>|<organization\s)"
t_ORGANIZATION_TAG_CLOSE=r'</organization>'
t_STANDARD_DESCRIPTION_TAG_OPEN=r"(<standard-description>|<standard-description\s)"
t_STANDARD_DESCRIPTION_TAG_CLOSE=r'</standard-description>'
t_RELATED_TOPIC_TAG_OPEN=r"(<related-topic>|<related-topic\s)"
t_RELATED_TOPIC_TAG_CLOSE=r'</related-topic>'
#t_STRING=r'(\w|\s|-|&|\?|;|,|\.|:|%|\(|\)|\/|\'|\!)+'   


# A regular expression rule with some action code
def t_DATE(t):
     r'(0{0,1}[1-9]|1[0-2])/(0{0,1}[1-9]|[12][0-9]|3[01])/(\d{4})' 
     return t
def t_TIME(t):
     r'(([01]?[0-9])|2[0-3]):([0-5][0-9]):([0-5][0-9])'    
     return t
def t_ULR(t):
     r'(URL\s+"([^"]+)")|(https://[^"]+)|(http://[^"]+)'
     return t

def t_DECNUMBER(t):
     r'\d+\.\d+'
     t.value = float(t.value)    
     return t
def t_NUMBER(t):
     r'\d+'
     t.value = int(t.value)        
     return t
def t_STRING(t):
     r'(\w|\+|\s|ि|्|ी|\#|-|&|\?|;|,|\.|:|%|\(|\)|\/|\'|\!)+' 
     t.type=reserved.get(t.value,'STRING')
     return t
 
 # Define a rule so we can track line numbers
def t_newline(t):
     r'\n+'
     t.lexer.lineno += len(t.value)
 
# A string containing ignored characters (spaces and tabs)
t_ignore  = ' \t\"'
 
# Error handling rule
def t_error(t):
     global output
     print("Illegal character '%s'" % t.value[0])
     output=output+str("Illegal character '%s'" % t.value[0])+"\n"
     t.lexer.skip(1)
 
# Build the lexer
lexer = lex.lex()

#Read file
with open('mplus_resumido.xml','r') as f:
     lines=f.read()
print(lines)
# Test it out
data = lines
 
# Give the lexer some input
lexer.input(data)
 
output=""
# Tokenize
while True:
     
     tok = lexer.token()
     if not tok: 
         break      # No more input
     with open('output.txt','w') as f1:
          f1.write(output)

          
     print(tok.value) #prints only string porque eso nos dijo la profe que hicieramos
     output=output+str(tok)+"\n" #for debugging/extra info imprimimos el token entero
