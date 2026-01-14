import ply.lex as lex
reserved = {
    # 'class':'CLASS',
    # 'href':'HREF',
    'العربية': 'LANGUAGE',
    'Arabic': 'LANGUAGE',
    'myanma bhasa': 'LANGUAGE',
    'Burmese': 'LANGUAGE',
    '简体中文': 'LANGUAGE',
    'Chinese, Simplified (Mandarin dialect)': 'LANGUAGE',
    '繁體中文': 'LANGUAGE',
    'Chinese, Traditional (Cantonese dialect)': 'LANGUAGE',
    'français': 'LANGUAGE',
    'French': 'LANGUAGE',
    'Deutsch': 'LANGUAGE',
    'German': 'LANGUAGE',
    'Kreyol ayisyen': 'LANGUAGE',
    'Haitian Creole': 'LANGUAGE',
    'हिन्दी': 'LANGUAGE',
    'Hindi': 'LANGUAGE',
    '日本語': 'LANGUAGE',
    'Japanese': 'LANGUAGE',
    '한국어': 'LANGUAGE',
    'Korean': 'LANGUAGE',
    'नेपाली': 'LANGUAGE',
    'Nepali': 'LANGUAGE',
    'português': 'LANGUAGE',
    'Portuguese': 'LANGUAGE',
    'Русский': 'LANGUAGE',
    'Russian': 'LANGUAGE',
    'Af-Soomaali ': 'LANGUAGE',
    'Somali': 'LANGUAGE',
    'español': 'LANGUAGE',
    'English': 'LANGUAGE',
    'Spanish': 'LANGUAGE',
}
print(reserved)
# List of token names.   This is always required
tokens = [
    'ARIA_A',
    'TYPE_A',
    'TARGET_A',
    'SRC_A',
    'STYLE_A',
    'ALT_A',
    'LINKTEXT_A',
    'DATE',
    'SUMMARY_A',
    'TIME',
    'VERSION_A',
    'ENCODING_A',
    'TOTAL_A',
    'META_DESC_A',
    'TITLE_A',
    'URL_A',
    'ID_A',
    'HREF_A',
    'CLASS_A',
    'TID_A',
    'BORDER_A',
    'SCOPE_A',
    'WIDTH_A',
    'COLSPAN_A',
    'LANGUAGE_A',
    'DATE_CREATED_A',
    'VERNACULAR_NAME_A',
    'LANGUAGE_MAPPED_URL_A',
    'DATE_GENERATED_A',
    'DOCTYPE_OPEN_TAG',
    'HEADER_OPEN_TAG',
    'HEADER_CLOSE_TAG',
    'HEALTH_TOPIC_OPEN_TAG',
    'HEALTH_TOPIC_CLOSE_TAG',
    'ALSO_CALLED_TAG',
    'ALSO_CALLED_END_TAG',
    'FULL_SUMMARY_TAG',
    'FULL_SUMMARY_END_TAG',
    'P_CLOSE_TAG',
    'P_OPEN_TAG',
    'P_FULL_OPEN_TAG',
    'A_OPEN_TAG',
    'A_CLOSE_TAG',
    'UL_OPEN_TAG',
    'UL_CLOSE_TAG',
    'LI_OPEN_TAG',
    'LI_CLOSE_TAG',
    'H3_OPEN_TAG',
    'H3_CLOSE_TAG',
    'I_OPEN_TAG',
    'I_CLOSE_TAG',
    'TABLE_OPEN_TAG',
    'TABLE_CLOSE_TAG',
    'THEAD_OPEN_TAG',
    'THEAD_CLOSE_TAG',
    'TH_OPEN_TAG',
    'TH_CLOSE_TAG',
    'TR_OPEN_TAG',
    'TR_CLOSE_TAG',
    'TBODY_OPEN_TAG',
    'TBODY_CLOSE_TAG',
    'TD_OPEN_TAG',
    'TD_CLOSE_TAG',
    'QUALIFIER_OPEN_TAG',
    'QUALIFIER_CLOSE_TAG',
    'EM_OPEN_TAG',
    'EM_CLOSE_TAG',
    'BR_OPEN_TAG',
    'BR_CLOSE_TAG',
    'B_OPEN_TAG',
    'B_CLOSE_TAG',
    'TOPIC_OPEN_TAG',
    'TOPIC_UPPERCASE_OPEN_TAG',
    'TOPIC_CLOSE_TAG',
    'H4_OPEN_TAG',
    'H4_CLOSE_TAG',
    'H2_OPEN_TAG',
    'H2_CLOSE_TAG',
    'IMG_OPEN_TAG',
    'IMG_CLOSE_TAG',
    'COMMENT_OPEN_TAG',
    'STYLE_OPEN_TAG',
    'STYLE_CLOSE_TAG',
    'STRONG_OPEN_TAG',
    'STRONG_CLOSE_TAG',
    'SLASH_CLOSE_TAG',
    'DECNUMBER',
    'XML_OPEN_TAG',
    'XML_CLOSE_TAG',
    'GROUP_OPEN_TAG',
    'GROUP_CLOSE_TAG',
    'LANGUAGE_MAPPED_TOPIC_OPEN_TAG',
    'LANGUAGE_MAPPED_TOPIC_CLOSE_TAG',
    'MESH_HEADING_OPEN_TAG',
    'MESH_HEADING_CLOSE_TAG',
    'DESCRIPTOR_OPEN_TAG',
    'DESCRIPTOR_CLOSE_TAG',
    'OTHER_LANGUAGE_OPEN_TAG',
    'OTHER_LANGUAGE_CLOSE_TAG',
    'PRIMARY_INSTITUTE_OPEN_TAG',
    'PRIMARY_INSTITUTE_CLOSE_TAG',
    'SEE_REFERENCE_OPEN_TAG',
    'SEE_REFERENCE_CLOSE_TAG',
    'SITE_OPEN_TAG',
    'SITE_CLOSE_TAG',
    'INFORMATION_CATEGORY_OPEN_TAG',
    'INFORMATION_CATEGORY_CLOSE_TAG',
    'ORGANIZATION_OPEN_TAG',
    'ORGANIZATION_CLOSE_TAG',
    'STANDARD_DESCRIPTION_OPEN_TAG',
    'STANDARD_DESCRIPTION_CLOSE_TAG',
    'RELATED_TOPIC_OPEN_TAG',
    'RELATED_TOPIC_CLOSE_TAG',
    'NUMBER',
    'ASSING',
    'URL',
    'STRING']+list(reserved.values())


# Regular expression rules for simple tokens
t_ASSING = r'\='
t_SLASH_CLOSE_TAG = r'\>'
t_HEADER_OPEN_TAG = r'<health-topics+\s'
t_HEADER_CLOSE_TAG = r'</health-topics>'
t_ALSO_CALLED_TAG = r'<also-called>'
t_ALSO_CALLED_END_TAG = r'</also-called>'
t_FULL_SUMMARY_TAG = r'<full-summary>'
t_DOCTYPE_OPEN_TAG = r'\<\!DOCTYPE\s+'
t_FULL_SUMMARY_END_TAG = r'</full-summary>'
t_HEALTH_TOPIC_OPEN_TAG = r'(<health-topic\s)'
t_HEALTH_TOPIC_CLOSE_TAG = r'(</health-topic>)'
t_P_CLOSE_TAG = r'</p>|</p.>|<p />'
t_P_OPEN_TAG = r'<p\s|<p.\s'
t_P_FULL_OPEN_TAG = r'<p>|<p.>|<p>\s'
t_A_OPEN_TAG = r"(<a>|<a\s)"
t_A_CLOSE_TAG = r'</a>'
t_UL_OPEN_TAG = r'<ul>'
t_UL_CLOSE_TAG = r'</ul>'
t_LI_OPEN_TAG = r'<li>'
t_LI_CLOSE_TAG = r'</li>'
t_H3_OPEN_TAG = r'<h3>|<h3\s'
t_H3_CLOSE_TAG = r'</h3>'
t_BR_OPEN_TAG = r'<br>|<br\s'
t_BR_CLOSE_TAG = r'</br>|<br/>'
t_I_OPEN_TAG = r'<i>|<i\s'
t_I_CLOSE_TAG = r'</i>'
t_TABLE_OPEN_TAG = r'<table>|<table\s'
t_TABLE_CLOSE_TAG = r'</table>'
t_THEAD_OPEN_TAG = r'<thead>|<thead\s'
t_THEAD_CLOSE_TAG = r'</thead>'
t_TH_OPEN_TAG = r'<th>|<th\s'
t_TH_CLOSE_TAG = r'</th>'
t_TR_OPEN_TAG = r'<tr>|<tr\s'
t_TR_CLOSE_TAG = r'</tr>'
t_TBODY_OPEN_TAG = r'<tbody>|<tbody\s'
t_TBODY_CLOSE_TAG = r'</tbody>'
t_TD_OPEN_TAG = r'<td>|<td\s'
t_TD_CLOSE_TAG = r'</td>'
t_QUALIFIER_OPEN_TAG = r'<qualifier>|<qualifier\s'
t_QUALIFIER_CLOSE_TAG = r'</qualifier>'
t_EM_OPEN_TAG = r'<em>|<em\s'
t_EM_CLOSE_TAG = r'</em>'
t_B_OPEN_TAG = r'<b>|<b\s'
t_B_CLOSE_TAG = r'</b>'
t_TOPIC_UPPERCASE_OPEN_TAG = r'<TOPIC>|<TOPIC\s'
t_TOPIC_OPEN_TAG = r'<topic>|<topic\s'
t_TOPIC_CLOSE_TAG = r'</topic>'
t_H2_OPEN_TAG = r'<h2>|<h2\s'
t_H2_CLOSE_TAG = r'</h2>'
t_H4_OPEN_TAG = r'<h4>|<h4\s'
t_H4_CLOSE_TAG = r'</h4>'
t_COMMENT_OPEN_TAG = r'<!--'
t_STYLE_OPEN_TAG = r'<style>|<style\s'
t_STYLE_CLOSE_TAG = r'</style>'
t_IMG_OPEN_TAG = r'<img>|<img\s'
t_IMG_CLOSE_TAG = r'</img>'
t_STRONG_OPEN_TAG = r'<strong>|<strong\s'
t_STRONG_CLOSE_TAG = r'</strong>'
t_XML_OPEN_TAG = r'\<\?xml\s+'
t_GROUP_OPEN_TAG = r"(<group>|<group\s)"
t_GROUP_CLOSE_TAG = r'</group>'
t_LANGUAGE_MAPPED_TOPIC_OPEN_TAG = r"(<language-mapped-topic>|<language-mapped-topic\s)"
t_LANGUAGE_MAPPED_TOPIC_CLOSE_TAG = r'</language-mapped-topic>'
t_MESH_HEADING_OPEN_TAG = r"(<mesh-heading>|<mesh-heading\s)"
t_MESH_HEADING_CLOSE_TAG = r'</mesh-heading>'
t_DESCRIPTOR_OPEN_TAG = r"(<descriptor>|<descriptor\s)"
t_DESCRIPTOR_CLOSE_TAG = r'</descriptor>'
t_OTHER_LANGUAGE_OPEN_TAG = r"(<other-language>|<other-language\s)"
t_OTHER_LANGUAGE_CLOSE_TAG = r'</other-language>'
t_PRIMARY_INSTITUTE_OPEN_TAG = r"(<primary-institute>|<primary-institute\s)"
t_PRIMARY_INSTITUTE_CLOSE_TAG = r'</primary-institute>'
t_SEE_REFERENCE_OPEN_TAG = r"(<see-reference>|<see-reference\s)"
t_SEE_REFERENCE_CLOSE_TAG = r'</see-reference>'
t_SITE_OPEN_TAG = r"(<site>|<site\s)"
t_SITE_CLOSE_TAG = r'</site>'
t_INFORMATION_CATEGORY_OPEN_TAG = r"(<information-category>|<information-category\s)"
t_INFORMATION_CATEGORY_CLOSE_TAG = r'</information-category>'
t_ORGANIZATION_OPEN_TAG = r"(<organization>|<organization\s)"
t_ORGANIZATION_CLOSE_TAG = r'</organization>'
t_STANDARD_DESCRIPTION_OPEN_TAG = r"(<standard-description>|<standard-description\s)"
t_STANDARD_DESCRIPTION_CLOSE_TAG = r'</standard-description>'
t_RELATED_TOPIC_OPEN_TAG = r"(<related-topic>|<related-topic\s)"
t_RELATED_TOPIC_CLOSE_TAG = r'</related-topic>'


# A regular expression rule with some action code
def t_DATE(t):
    r'(0{0,1}[1-9]|1[0-2])/(0{0,1}[1-9]|[12][0-9]|3[01])/(\d{4})'
    return t


def t_TIME(t):
    r'(([01]?[0-9])|2[0-3]):([0-5][0-9]):([0-5][0-9])'
    return t


def t_URL(t):
    r'(URL\s+"([^"]+)")|(https://[^"]+)|(http://[^"]+)'
    return t


def t_TOTAL_A(t):
    r'total\='
    return t


def t_DATE_GENERATED_A(t):
    r'date-generated\='
    return t


def t_VERSION_A(t):
    r'version\='
    return t


def t_ENCODING_A(t):
    r'encoding\='
    return t


def t_META_DESC_A(t):
    r'meta-desc\='
    return t


def t_TITLE_A(t):
    r'title\='
    return t


def t_URL_A(t):
    r'url\='
    return t


def t_ID_A(t):
    r'id\=|ID\='
    return t


def t_LINKTEXT_A(t):
    r'(LINKTEXT\=)|(linktext\=)'
    return t


def t_SUMMARY_A(t):
    r'summary\='
    return t


def t_TID_A(t):
    r'tid\='
    return t


def t_BORDER_A(t):
    r'border\='
    return t


def t_SCOPE_A(t):
    r'scope\='
    return t


def t_COLSPAN_A(t):
    r'colspan\='
    return t


def t_WIDTH_A(t):
    r'width\='
    return t


def t_HREF_A(t):
    r'href\='
    return t


def t_CLASS_A(t):
    r'class\='
    return t


def t_SRC_A(t):
    r'src='
    return t


def t_ALT_A(t):
    r'alt='
    return t


def t_STYLE_A(t):
    r'style='
    return t


def t_TARGET_A(t):
    r'target='
    return t

def t_ARIA_A(t):
    r'aria-describedby='
    return t

def t_TYPE_A(t):
    r'type='
    return t


def t_LANGUAGE_A(t):
    r'language\='
    return t


def t_DATE_CREATED_A(t):
    r'date-created\='
    return t


def t_VERNACULAR_NAME_A(t):
    r'vernacular-name\='
    return t


def t_LANGUAGE_MAPPED_URL_A(t):
    r'language-mapped-url\='
    return t


def t_XML_CLOSE_TAG(t):
    r'\?\>'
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
    r'(\}|\{|@|\]|\[|\||\w|\+|\s|ि|्|ी|\#|-|&|\?|;|,|\.|:|%|\(|\)|\/|\'|\!|\¿|\े|\ा|\¡|\া|\ং|\’|\ា|\ស|\ខ|\្|\ម|\​េ|[\u0080-\u2900])+'
    t.type = reserved.get(t.value, 'STRING')
    return t

# Define a rule so we can track line numbers


def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)


# A string containing ignored characters (spaces and tabs)
t_ignore = '\n \t\"'

# Error handling rule


def t_error(t):
    global output
    print("Illegal character '%s'" % t.value[0])
    output = output+str("Illegal character '%s'" % t.value[0])+"\n"
    outputIllegal = outputIllegal + \
        str("Illegal character '%s'" % t.value[0])+"\n"
    t.lexer.skip(1)

# Build the lexer
