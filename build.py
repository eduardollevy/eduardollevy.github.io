import re, json, html
from pathlib import Path

ICONES = {"javascript": "M0 0h24v24H0V0zm22.034 18.276c-.175-1.095-.888-2.015-3.003-2.873-.736-.345-1.554-.585-1.797-1.14-.091-.33-.105-.51-.046-.705.15-.646.915-.84 1.515-.66.39.12.75.42.976.9 1.034-.676 1.034-.676 1.755-1.125-.27-.42-.404-.601-.586-.78-.63-.705-1.469-1.065-2.834-1.034l-.705.089c-.676.165-1.32.525-1.71 1.005-1.14 1.291-.811 3.541.569 4.471 1.365 1.02 3.361 1.244 3.616 2.205.24 1.17-.87 1.545-1.966 1.41-.811-.18-1.26-.586-1.755-1.336l-1.83 1.051c.21.48.45.689.81 1.109 1.74 1.756 6.09 1.666 6.871-1.004.029-.09.24-.705.074-1.65l.046.067zm-8.983-7.245h-2.248c0 1.938-.009 3.864-.009 5.805 0 1.232.063 2.363-.138 2.711-.33.689-1.18.601-1.566.48-.396-.196-.597-.466-.83-.855-.063-.105-.11-.196-.127-.196l-1.825 1.125c.305.63.75 1.172 1.324 1.517.855.51 2.004.675 3.207.405.783-.226 1.458-.691 1.811-1.411.51-.93.402-2.07.397-3.346.012-2.054 0-4.109 0-6.179l.004-.056z", "html5": "M1.5 0h21l-1.91 21.563L11.977 24l-8.564-2.438L1.5 0zm7.031 9.75l-.232-2.718 10.059.003.23-2.622L5.412 4.41l.698 8.01h9.126l-.326 3.426-2.91.804-2.955-.81-.188-2.11H6.248l.33 4.171L12 19.351l5.379-1.443.744-8.157H8.531z", "css": "M0 0v20.16A3.84 3.84 0 0 0 3.84 24h16.32A3.84 3.84 0 0 0 24 20.16V3.84A3.84 3.84 0 0 0 20.16 0Zm14.256 13.08c1.56 0 2.28 1.08 2.304 2.64h-1.608c.024-.288-.048-.6-.144-.84-.096-.192-.288-.264-.552-.264-.456 0-.696.264-.696.84-.024.576.288.888.768 1.08.72.288 1.608.744 1.92 1.296q.432.648.432 1.656c0 1.608-.912 2.592-2.496 2.592-1.656 0-2.4-1.032-2.424-2.688h1.68c0 .792.264 1.176.792 1.176.264 0 .456-.072.552-.24.192-.312.24-1.176-.048-1.512-.312-.408-.912-.6-1.32-.816q-.828-.396-1.224-.936c-.24-.36-.36-.888-.36-1.536 0-1.44.936-2.472 2.424-2.448m5.4 0c1.584 0 2.304 1.08 2.328 2.64h-1.608c0-.288-.048-.6-.168-.84-.096-.192-.264-.264-.528-.264-.48 0-.72.264-.72.84s.288.888.792 1.08c.696.288 1.608.744 1.92 1.296.264.432.408.984.408 1.656.024 1.608-.888 2.592-2.472 2.592-1.68 0-2.424-1.056-2.448-2.688h1.68c0 .744.264 1.176.792 1.176.264 0 .456-.072.552-.24.216-.312.264-1.176-.048-1.512-.288-.408-.888-.6-1.32-.816-.552-.264-.96-.576-1.2-.936s-.36-.888-.36-1.536c-.024-1.44.912-2.472 2.4-2.448m-11.031.018c.711-.006 1.419.198 1.839.63.432.432.672 1.128.648 1.992H9.336c.024-.456-.096-.792-.432-.96-.312-.144-.768-.048-.888.24-.12.264-.192.576-.168.864v3.504c0 .744.264 1.128.768 1.128a.65.65 0 0 0 .552-.264c.168-.24.192-.552.168-.84h1.776c.096 1.632-.984 2.712-2.568 2.688-1.536 0-2.496-.864-2.472-2.472v-4.032c0-.816.24-1.44.696-1.848.432-.408 1.146-.624 1.857-.63", "python": "M11.858 0c-.978.005-1.913.088-2.736.234C6.7.662 6.26 1.558 6.26 3.21v2.182h5.725v.727H4.111c-1.664 0-3.121 1-3.577 2.903-.526 2.181-.549 3.542 0 5.82.407 1.694 1.379 2.902 3.043 2.902h1.969v-2.616c0-1.89 1.635-3.557 3.576-3.557h5.72c1.591 0 2.862-1.31 2.862-2.91v-5.45c0-1.553-1.309-2.718-2.863-2.977A18 18 0 0 0 11.858 0M8.762 1.755c.591 0 1.074.491 1.074 1.095 0 .601-.483 1.087-1.074 1.087A1.08 1.08 0 0 1 7.688 2.85c0-.604.48-1.095 1.074-1.095m9.656 4.364v2.543c0 1.971-1.671 3.63-3.577 3.63H9.122c-1.566 0-2.862 1.34-2.862 2.91v5.452c0 1.551 1.349 2.464 2.862 2.91 1.813.532 3.55.628 5.72 0 1.44-.418 2.862-1.258 2.862-2.91V18.47h-5.719v-.727h8.582c1.664 0 2.284-1.16 2.862-2.903.598-1.793.573-3.518 0-5.819-.41-1.656-1.196-2.903-2.862-2.903zm-3.216 13.807a1.08 1.08 0 0 1 1.074 1.088c0 .604-.48 1.094-1.074 1.094-.592 0-1.075-.49-1.075-1.094 0-.601.483-1.088 1.075-1.088", "supabase": "M11.9 1.036c-.015-.986-1.26-1.41-1.874-.637L.764 12.05C-.33 13.427.65 15.455 2.409 15.455h9.579l.113 7.51c.014.985 1.259 1.408 1.873.636l9.262-11.653c1.093-1.375.113-3.403-1.645-3.403h-9.642z", "github": "M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12", "googlechrome": "M12 0C8.21 0 4.831 1.757 2.632 4.501l3.953 6.848A5.454 5.454 0 0 1 12 6.545h10.691A12 12 0 0 0 12 0zM1.931 5.47A11.943 11.943 0 0 0 0 12c0 6.012 4.42 10.991 10.189 11.864l3.953-6.847a5.45 5.45 0 0 1-6.865-2.29zm13.342 2.166a5.446 5.446 0 0 1 1.45 7.09l.002.001h-.002l-5.344 9.257c.206.01.413.016.621.016 6.627 0 12-5.373 12-12 0-1.54-.29-3.011-.818-4.364zM12 16.364a4.364 4.364 0 1 1 0-8.728 4.364 4.364 0 0 1 0 8.728Z", "claude": "m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"}
OUT = Path(__file__).resolve().parent
SITE = "https://eduardollevy.github.io/"
EMAIL = "eduardolevy.it@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/eduardolevysp/"
GITHUB = "https://github.com/eduardollevy"


def si(name):
    path = ICONES[name]
    return f'<symbol id="{name}" viewBox="0 0 24 24" fill="currentColor"><path d="{path}"/></symbol>'


def stroke(id_, inner, vb="0 0 24 24"):
    return (f'<symbol id="{id_}" viewBox="{vb}" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round">{inner}</symbol>')


SPRITE = "".join([
    si("javascript"), si("html5"), si("css"), si("python"), si("supabase"),
    si("github"), si("googlechrome"), si("claude"),
    stroke("database", '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>'),
    stroke("cloud", '<path d="M17.5 19H7a5 5 0 1 1 1.1-9.9A6 6 0 0 1 19.6 11 4 4 0 0 1 17.5 19z"/>'),
    stroke("table", '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M3 15h18M9 4v16"/>'),
    stroke("windows", '<rect x="3" y="3" width="8" height="8" rx="1"/><rect x="13" y="3" width="8" height="8" rx="1"/><rect x="3" y="13" width="8" height="8" rx="1"/><rect x="13" y="13" width="8" height="8" rx="1"/>'),
    stroke("sparkle", '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>'),
    stroke("sun", '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'),
    stroke("moon", '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>'),
    stroke("mail", '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'),
    stroke("external", '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>'),
    stroke("code", '<path d="M8 6l-6 6 6 6M16 6l6 6-6 6"/>'),
    stroke("home", '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/>'),
    stroke("grid", '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>'),
    stroke("route", '<circle cx="6" cy="19" r="2.5"/><circle cx="18" cy="5" r="2.5"/><path d="M8.5 19H16a3.5 3.5 0 0 0 0-7H8a3.5 3.5 0 0 1 0-7h7.5"/>'),
    stroke("user", '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>'),
    '<symbol id="linkedin" viewBox="0 0 16 16" fill="currentColor"><path d="M0 1.146C0 .513.526 0 1.175 0h13.65C15.474 0 16 .513 16 1.146v13.708c0 .633-.526 1.146-1.175 1.146H1.175C.526 16 0 15.487 0 14.854zm4.943 12.248V6.169H2.542v7.225zm-1.2-8.212c.837 0 1.358-.554 1.358-1.248-.015-.709-.52-1.248-1.342-1.248S2.4 3.226 2.4 3.934c0 .694.521 1.248 1.327 1.248zm4.908 8.212V9.359c0-.216.016-.432.08-.586.173-.431.568-.878 1.232-.878.869 0 1.216.662 1.216 1.634v3.865h2.401V9.25c0-2.22-1.184-3.252-2.764-3.252-1.274 0-1.845.7-2.165 1.193v.025h-.016l.016-.025V6.169h-2.4c.03.678 0 7.225 0 7.225z"/></symbol>',
])


def ic(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#{name}"/></svg>'


TOOLS = [("javascript", "JavaScript", "#f7df1e", "#000"), ("html5", "HTML", "#e34f26", "#fff"),
         ("css", "CSS", "#663399", "#fff"), ("python", "Python", "#3776ab", "#fff"),
         ("database", "SQL Server", "#cc2927", "#fff"), ("cloud", "Azure", "#0078d4", "#fff"),
         ("supabase", "Supabase", "#1c1c1c", "#fff"),
         ("github", "GitHub", "#181717", "#fff"), ("googlechrome", "DevTools", "#4285f4", "#fff"),
         ("claude", "Claude", "#d97757", "#fff"), ("sparkle", "ChatGPT", "#0b0b0c", "#fff"),
         ("table", "Excel", "#1e2a56", "#fff"), ("windows", "Windows", "#00a4ef", "#fff")]

T = {
    "pt": dict(
        lang="pt-BR", locale="pt_BR", base="", other="en/", other_label="EN", other_aria="EN, read in English",
        title="Eduardo Levy · Analista de Sistemas",
        desc="Portfólio de Eduardo Levy, analista de sistemas em São Paulo. Sustentação de sistemas web, SQL Server, APIs, Azure e apps próprios com JavaScript e Supabase.",
        skip="Pular para o conteúdo", home_aria="Eduardo Levy, voltar ao início",
        nav=[("inicio", "Início", "home"), ("projetos", "Projetos", "grid"), ("trajetoria", "Trajetória", "route"), ("sobre", "Sobre", "user"), ("contato", "Contato", "mail")],
        theme_aria="Trocar tema claro e escuro", cta="Vamos conversar",
        greet="Olá,", iam="eu sou o", role="Analista de Sistemas Jr",
        lead1='Trabalho na <strong>BNP Soluções em TI</strong> cuidando de sistemas web de gestão pública da cultura. Investigo cada problema até achar a causa e entrego ao time a análise pronta para corrigir.',
        lead2='Sou graduado em <strong>Análise e Desenvolvimento de Sistemas</strong> pela Cruzeiro do Sul e, nas horas livres, crio meus próprios apps para resolver problemas do dia a dia.',
        btn_projects="Ver meus projetos", photo_alt="Eduardo Levy, de braços cruzados", badge="São Paulo, Brasil",
        tools_title="Ferramentas que uso", tools_aria="Ferramentas que uso",
        proj_title='Projetos que <span class="highlight">construí</span>',
        proj_lead="Apps que uso todos os dias. Abra para ver funcionando ou confira o código.",
        open_app="Abrir app", see_code="Código",
        projects=[
            ("flux", "cover-flux", "flux", "Finanças pessoais", "FLUX",
             "Mostra o saldo dia a dia pelos próximos 12 meses. Junta entradas, saídas, parcelas e fatura do cartão para eu saber antes como o dinheiro vai estar em cada data."),
            ("ctrl", "cover-ctrl", "ctrl", "Painel de resultados", "Ctrl",
             "Reúne em um lugar o registro das entradas, um calendário com o resultado de cada dia e gráficos com os números do período."),
            ("nosso-lar", "cover-lar", "nosso-lar", "Enxoval da casa", "Nosso Lar",
             "Organiza as compras da casa por cômodo e por loja, com o total gasto e o que ainda falta. Duas pessoas usam juntas e tudo atualiza na hora."),
        ],
        proj_tools=["HTML", "CSS", "JavaScript", "Supabase", "PWA"],
        journey_title='Minha <span class="highlight">trajetória</span>',
        journey_lead="Do atendimento à análise de sistemas, cada passo me ensinou a entender quem usa e o que está por trás da tela.",
        now="Atual",
        jobs=[
            ("set. 2026 até hoje", True, "Analista de Sistemas Jr", "BNP Soluções em TI",
             "Cuido de sistemas web usados em editais, contratações e acompanhamento de contratos da cultura. Reproduzo cada caso, confiro as regras de negócio, consulto APIs, logs e banco no Azure e, quando precisa de correção, entrego ao time de desenvolvimento o ponto exato da falha."),
            ("set. 2025 a ago. 2026", False, "Analista de Suporte", "MaxxGroup",
             "Atendi lojas de varejo com ERP Linx, TOTVS e notas fiscais, sempre olhando o impacto na venda. Usei consultas em SQL Server para achar a causa dos problemas e fechei com 92% das resoluções dentro do prazo."),
            ("out. 2024 a jul. 2025", False, "Analista de Treinamento Jr", "Verisure",
             "Criei e apliquei treinamentos, apostilas e vídeos, e reorganizei o SharePoint da área para cada pessoa achar o material certo sem perder tempo."),
            ("abr. 2023 a set. 2024", False, "Operador de Contact Center", "Verisure",
             "Primeiro contato com uma operação de alto volume. Bati 100% das metas por 12 meses seguidos e aprendi a ouvir de verdade quem está do outro lado."),
            ("jun. 2021 a mar. 2022", False, "Assistente Administrativo", "Construtora Tenda",
             "Como jovem aprendiz, organizei a documentação dos imóveis e acompanhei cada etapa da compra para nenhuma fase avançar incompleta."),
        ],
        edu=("2024 a 2026", "Análise e Desenvolvimento de Sistemas", "Universidade Cruzeiro do Sul",
             "Curso superior de tecnologia com foco em programação, banco de dados e engenharia de software."),
        about_title='Quem sou <span class="highlight">eu?</span>',
        about=[
            "Moro em São Paulo e comecei a trabalhar cedo, como jovem aprendiz na Construtora Tenda. Depois passei pelo atendimento e pelo treinamento na Verisure, onde aprendi a ouvir quem está do outro lado e a explicar o difícil de um jeito simples.",
            "Em 2024 entrei na faculdade de Análise e Desenvolvimento de Sistemas e fui para o suporte de varejo. Ali comecei a olhar além do sintoma e a buscar a causa no banco de dados. Hoje faço isso como analista de sistemas e, em casa, transformo problemas do meu dia a dia em apps.",
        ],
        goal_title='Meu <span class="highlight">objetivo</span>',
        goal="Crescer na análise e no desenvolvimento de sistemas, construindo software que resolve problemas reais de quem usa. Quero estar cada vez mais perto do código, sem perder o olhar de quem atende.",
        contact_title='Bora construir <span class="highlight">algo?</span>',
        contact_lead="Estou aberto a oportunidades em análise e desenvolvimento de sistemas. Me chama por onde preferir.",
        mail_label="Clique para copiar o e-mail", others="Outras redes",
        form_title="Ou mande uma mensagem por aqui", f_name="Seu nome", f_email="Seu e-mail", f_msg="Mensagem",
        f_send="Enviar mensagem", f_subject="Nova mensagem pelo portfólio", thanks_path="obrigado.html",
        footer="Feito por Eduardo Levy em São Paulo", back_top="Voltar ao topo",
        thanks_title="Mensagem enviada!", thanks_text="Obrigado pelo contato. Respondo o quanto antes.", thanks_back="Voltar ao portfólio",
    ),
    "en": dict(
        lang="en", locale="en_US", base="../", other="../", other_label="PT", other_aria="PT, ler em português",
        title="Eduardo Levy · Systems Analyst",
        desc="Portfolio of Eduardo Levy, systems analyst in São Paulo. Web systems support, SQL Server, APIs, Azure and personal apps built with JavaScript and Supabase.",
        skip="Skip to content", home_aria="Eduardo Levy, back to top",
        nav=[("inicio", "Home", "home"), ("projetos", "Projects", "grid"), ("trajetoria", "Journey", "route"), ("sobre", "About", "user"), ("contato", "Contact", "mail")],
        theme_aria="Switch light and dark theme", cta="Let's talk",
        greet="Hello,", iam="I'm", role="Junior Systems Analyst",
        lead1='I work at <strong>BNP Soluções em TI</strong> looking after public management web systems for the culture sector. I dig into every issue until I find the cause and hand the team an analysis that is ready to fix.',
        lead2='I hold a degree in <strong>Systems Analysis and Development</strong> from Cruzeiro do Sul University, and in my free time I build my own apps to solve everyday problems.',
        btn_projects="See my projects", photo_alt="Eduardo Levy with arms crossed", badge="São Paulo, Brazil",
        tools_title="Tools I use", tools_aria="Tools I use",
        proj_title='Projects I <span class="highlight">built</span>',
        proj_lead="Apps I use every day. Open them to see them running or check the code.",
        open_app="Open app", see_code="Code",
        projects=[
            ("flux", "cover-flux", "flux", "Personal finance", "FLUX",
             "Shows my balance day by day for the next 12 months. It brings together income, expenses, installments and the credit card bill so I know ahead of time where my money will be on each date."),
            ("ctrl", "cover-ctrl", "ctrl", "Results dashboard", "Ctrl",
             "Keeps every entry in one place, with a calendar showing each day's result and charts with the numbers for the period."),
            ("nosso-lar", "cover-lar", "nosso-lar", "Home essentials", "Nosso Lar",
             "Organizes purchases for a new home by room and by store, with the total spent and what is still missing. Two people use it together and everything updates instantly."),
        ],
        proj_tools=["HTML", "CSS", "JavaScript", "Supabase", "PWA"],
        journey_title='My <span class="highlight">journey</span>',
        journey_lead="From customer service to systems analysis, every step taught me to understand the people using a system and what sits behind the screen.",
        now="Current",
        jobs=[
            ("Sep 2026 to now", True, "Junior Systems Analyst", "BNP Soluções em TI",
             "I look after web systems used for public funding calls, hiring and contract monitoring in the culture sector. I reproduce each case, check the business rules, query APIs, logs and the database on Azure, and when a fix is needed I give the development team the exact point of failure."),
            ("Sep 2025 to Aug 2026", False, "Support Analyst", "MaxxGroup",
             "Supported retail stores using Linx ERP, TOTVS and invoicing, always weighing the impact on sales. I used SQL Server queries to find the root cause of issues and closed with 92% of resolutions within the deadline."),
            ("Oct 2024 to Jul 2025", False, "Junior Training Analyst", "Verisure",
             "Created and delivered trainings, handbooks and videos, and reorganized the team's SharePoint so everyone could find the right material quickly."),
            ("Apr 2023 to Sep 2024", False, "Contact Center Agent", "Verisure",
             "My first high volume operation. I hit 100% of my targets for 12 months in a row and learned to really listen to the person on the other side."),
            ("Jun 2021 to Mar 2022", False, "Administrative Assistant", "Construtora Tenda",
             "As an apprentice, I organized property paperwork and followed each step of the purchase so no stage moved forward incomplete."),
        ],
        edu=("2024 to 2026", "Systems Analysis and Development", "Cruzeiro do Sul University",
             "Technology degree focused on programming, databases and software engineering."),
        about_title='Who <span class="highlight">am I?</span>',
        about=[
            "I live in São Paulo and started working early, as an apprentice at Construtora Tenda. Then I moved through customer service and training at Verisure, where I learned to listen to the person on the other side and to explain hard things in a simple way.",
            "In 2024 I started my degree in Systems Analysis and Development and moved to retail support. That is where I began looking past the symptom and searching for the cause in the database. Today I do that as a systems analyst, and at home I turn my everyday problems into apps.",
        ],
        goal_title='My <span class="highlight">goal</span>',
        goal="To grow in systems analysis and development, building software that solves real problems for the people who use it. I want to get closer and closer to the code without losing the eye of someone who has been on the support side.",
        contact_title='Let\'s build <span class="highlight">something?</span>',
        contact_lead="I am open to opportunities in systems analysis and development. Reach out however you prefer.",
        mail_label="Click to copy the email", others="Other networks",
        form_title="Or send me a message here", f_name="Your name", f_email="Your email", f_msg="Message",
        f_send="Send message", f_subject="New message from the portfolio", thanks_path="en/obrigado.html",
        footer="Made by Eduardo Levy in São Paulo", back_top="Back to top",
        thanks_title="Message sent!", thanks_text="Thanks for reaching out. I will reply as soon as I can.", thanks_back="Back to the portfolio",
    ),
}

HEAD_THEME = """<script>(function(){var t;try{t=localStorage.getItem("theme")}catch(e){}if(!t){t=window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"}document.documentElement.setAttribute("data-theme",t)})();</script>"""


import hashlib
def ver(path):
    return hashlib.md5((OUT / path).read_bytes()).hexdigest()[:8]


def head(t, canonical, title=None):
    b = t["base"]
    title = title or t["title"]
    return f"""<!doctype html>
<html lang="{t['lang']}" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{t['desc']}">
  <meta name="author" content="Eduardo Levy Santos Portella">
  <meta name="theme-color" content="#f4f2ec" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#0c0d11" media="(prefers-color-scheme: dark)">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="pt-BR" href="{SITE}">
  <link rel="alternate" hreflang="en" href="{SITE}en/">
  <link rel="icon" href="{b}assets/img/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{b}assets/img/apple-touch-icon.png">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Eduardo Levy">
  <meta property="og:locale" content="{t['locale']}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{t['desc']}">
  <meta property="og:image" content="{SITE}assets/img/og.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preload" href="{b}assets/fonts/Geist-Variable.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{b}assets/css/site.css?v={ver('assets/css/site.css')}">
  {HEAD_THEME}
"""


def page(key):
    t = T[key]
    b = t["base"]
    canonical = SITE if key == "pt" else SITE + "en/"
    ld = {
        "@context": "https://schema.org", "@type": "ProfilePage", "url": canonical, "inLanguage": t["lang"],
        "mainEntity": {"@type": "Person", "name": "Eduardo Levy Santos Portella", "alternateName": "Eduardo Levy",
                       "jobTitle": t["role"], "url": SITE, "image": SITE + "assets/img/eduardo.webp",
                       "worksFor": {"@type": "Organization", "name": "BNP Soluções em TI"},
                       "alumniOf": {"@type": "CollegeOrUniversity", "name": "Universidade Cruzeiro do Sul"},
                       "sameAs": [GITHUB, LINKEDIN]}}
    nav = "".join(f'<li><a class="nav-link" href="#{i}" aria-label="{n}">{ic(k)}<span class="nav-label">{n}</span></a></li>' for i, n, k in t["nav"])
    tools = "".join(f'<li class="tool" style="--brand:{b_};--on:{o_}" title="{n}">{ic(i)}<span class="tool-name" aria-hidden="true">{n}</span><span class="sr">{n}</span></li>' for i, n, b_, o_ in TOOLS)
    ptools = "".join(f"<li>{x}</li>" for x in t["proj_tools"])
    projects = "".join(f"""
        <li class="project reveal">
          <div class="project-cover {cover}"><img src="{b}assets/img/{img}.webp" width="256" height="256" alt="" loading="lazy"></div>
          <div class="project-body">
            <span class="project-kicker">{kicker}</span>
            <h3 class="project-name">{name}</h3>
            <p class="project-desc">{desc}</p>
            <ul class="project-tools" aria-label="Tecnologias">{ptools}</ul>
            <div class="project-links">
              <a class="button button-primary" href="{SITE}{repo}/" target="_blank" rel="noopener noreferrer">{t['open_app']} {ic('external')}</a>
              <a class="button" href="{GITHUB}/{repo}" target="_blank" rel="noopener noreferrer">{ic('code')} {t['see_code']}</a>
            </div>
          </div>
        </li>""" for repo, cover, img, kicker, name, desc in t["projects"])
    jobs = "".join(f"""
        <li class="job reveal">
          <div class="job-when">{when}{f'<br><span class="job-now">{t["now"]}</span>' if now else ''}</div>
          <div>
            <h3 class="job-title">{title}</h3>
            <p class="job-company">{company}</p>
            <p class="job-text">{text}</p>
          </div>
        </li>""" for when, now, title, company, text in t["jobs"])
    ew, et, ec, ex = t["edu"]
    jobs += f"""
        <li class="job job-edu reveal">
          <div class="job-when">{ew}</div>
          <div>
            <h3 class="job-title">{et}</h3>
            <p class="job-company">{ec}</p>
            <p class="job-text">{ex}</p>
          </div>
        </li>"""
    about = "".join(f"<p>{p}</p>" for p in t["about"])
    is_pt = key == "pt"
    lang_switch = (f'<span class="lang-option" aria-current="true">PT</span><a class="lang-option" href="{t["other"]}" hreflang="en" aria-label="{t["other_aria"]}">EN</a>'
                   if is_pt else
                   f'<a class="lang-option" href="{t["other"]}" hreflang="pt-BR" aria-label="{t["other_aria"]}">PT</a><span class="lang-option" aria-current="true">EN</span>')

    return head(t, canonical) + f"""  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
  <script src="{b}assets/js/main.js?v={ver('assets/js/main.js')}"></script>
</head>
<body>
  <svg width="0" height="0" style="position:absolute" aria-hidden="true">{SPRITE}</svg>
  <a class="skip-link" href="#conteudo">{t['skip']}</a>
  <div class="header-sentinel" aria-hidden="true"></div>
  <header class="site-header">
    <div class="header-bar">
      <a class="logo" href="#inicio" aria-label="{t['home_aria']}"><span class="logo-mark" aria-hidden="true">E<span class="logo-dot">.</span></span></a>
      <nav class="site-nav" aria-label="Menu"><ul class="nav-list">{nav}</ul></nav>
      <div class="header-actions">
        <div class="lang-switch" role="group" aria-label="Idioma / Language">{lang_switch}</div>
        <button class="theme-toggle" type="button" data-theme-toggle aria-label="{t['theme_aria']}" aria-pressed="false">{ic('moon', 'icon icon-moon')}{ic('sun', 'icon icon-sun')}</button>
        <a class="header-cta" href="#contato">{t['cta']}</a>
      </div>
    </div>
  </header>

  <main id="conteudo">
    <section id="inicio" class="wrap" aria-labelledby="inicio-titulo">
      <div class="hero">
        <div>
          <p class="hero-greeting"><b data-greeting>{t['greet']}</b> {t['iam']}</p>
          <h1 id="inicio-titulo" class="hero-title">Eduardo <span class="highlight">Levy</span></h1>
          <p class="hero-role">{t['role']}</p>
          <p class="hero-lead">{t['lead1']}</p>
          <p class="hero-lead">{t['lead2']}</p>
          <div class="hero-actions">
            <a class="button button-primary" href="#projetos">{t['btn_projects']}</a>
            <a class="button" href="#contato">{t['cta']}</a>
          </div>
        </div>
        <figure class="hero-photo">
          <img src="{b}assets/img/eduardo.webp" width="900" height="1326" alt="{t['photo_alt']}" fetchpriority="high">
          <figcaption class="hero-badge">{t['badge']}</figcaption>
        </figure>
      </div>
      <h2 class="tools-title">{t['tools_title']}</h2>
      <div class="tools" data-marquee><ul class="tools-track" aria-label="{t['tools_aria']}">{tools}</ul></div>
    </section>

    <section id="projetos" class="wrap section" aria-labelledby="projetos-titulo">
      <div class="section-head">
        <div>
          <h2 id="projetos-titulo" class="section-title">{t['proj_title']}</h2>
          <p class="section-lead">{t['proj_lead']}</p>
        </div>
        <a class="button" href="{GITHUB}" target="_blank" rel="noopener noreferrer">{ic('github')} GitHub</a>
      </div>
      <ul class="projects">{projects}
      </ul>
    </section>

    <section id="trajetoria" class="wrap section" aria-labelledby="trajetoria-titulo">
      <div class="section-head">
        <div>
          <h2 id="trajetoria-titulo" class="section-title">{t['journey_title']}</h2>
          <p class="section-lead">{t['journey_lead']}</p>
        </div>
        <a class="button" href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">{ic('linkedin')} LinkedIn</a>
      </div>
      <ol class="timeline" style="list-style:none;margin:0;padding:0">{jobs}
      </ol>
    </section>

    <section id="sobre" class="wrap section" aria-labelledby="sobre-titulo">
      <h2 id="sobre-titulo" class="section-title">{t['about_title']}</h2>
      <div class="about reveal">{about}</div>
      <div class="goal reveal">
        <h3>{t['goal_title']}</h3>
        <p>{t['goal']}</p>
      </div>
    </section>

    <section id="contato" class="wrap section contact" aria-labelledby="contato-titulo">
      <div>
        <h2 id="contato-titulo" class="section-title">{t['contact_title']}</h2>
        <p class="contact-lead">{t['contact_lead']}</p>
        <button class="contact-email" type="button" data-copy-email="{EMAIL}">
          <span class="contact-email-icon">{ic('mail')}</span>
          <span>
            <span class="contact-email-label" aria-live="polite">{t['mail_label']}</span>
            <span class="contact-email-address">{EMAIL.replace('@', '@<wbr>')}</span>
          </span>
        </button>
        <ul class="social" aria-label="{t['others']}">
          <li><a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn" data-tooltip="LinkedIn">{ic('linkedin')}</a></li>
          <li><a href="{GITHUB}" target="_blank" rel="noopener noreferrer" aria-label="GitHub" data-tooltip="GitHub">{ic('github')}</a></li>
          <li><a href="mailto:{EMAIL}" aria-label="E-mail" data-tooltip="E-mail">{ic('mail')}</a></li>
        </ul>
      </div>
      <form class="form reveal" action="https://formsubmit.co/{EMAIL}" method="POST">
        <h3>{t['form_title']}</h3>
        <input type="hidden" name="_subject" value="{t['f_subject']}">
        <input type="hidden" name="_next" value="{SITE}{t['thanks_path']}">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_captcha" value="false">
        <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
        <label>{t['f_name']}<input name="nome" autocomplete="name" required></label>
        <label>{t['f_email']}<input type="email" name="email" autocomplete="email" required></label>
        <label>{t['f_msg']}<textarea name="mensagem" required></textarea></label>
        <button class="button button-primary" type="submit">{t['f_send']}</button>
      </form>
    </section>
  </main>

  <footer class="site-footer">
    <div class="wrap">
      <span>© 2026 · {t['footer']}</span>
      <a href="#inicio">{t['back_top']}</a>
    </div>
  </footer>
</body>
</html>
"""


def thanks(key):
    t = T[key]
    b = t["base"] if key == "pt" else "../"
    tt = dict(t); tt["base"] = b
    back = SITE if key == "pt" else SITE + "en/"
    return head(tt, SITE + t["thanks_path"], t["thanks_title"] + " · Eduardo Levy") + f"""  <meta name="robots" content="noindex">
</head>
<body>
  <main class="thanks">
    <div>
      <h1>{t['thanks_title'].replace('!', '')}<span class="highlight">!</span></h1>
      <p>{t['thanks_text']}</p>
      <a class="button button-primary" href="{back}">{t['thanks_back']}</a>
    </div>
  </main>
</body>
</html>
"""


(OUT / "index.html").write_text(page("pt"))
(OUT / "en" / "index.html").write_text(page("en"))
(OUT / "obrigado.html").write_text(thanks("pt"))
(OUT / "en" / "obrigado.html").write_text(thanks("en"))
print("ok")
