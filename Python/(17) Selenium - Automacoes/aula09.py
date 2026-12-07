# Aula09 - Tópicos avançados do Selenium
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

options = webdriver.ChromeOptions()

# Configurações avançadas do Selenium
'''options.add_argument("--headless=new")           # Executa o navegador em modo headless (sem interface gráfica)
options.add_argument("--window-size=1920,1080")  # Define o tamanho da janela do navegador

options.add_argument("--no-sandbox")             # Necessario para rodar como root no Docker
options.add_argument("--disable-dev-shm-usage")  # Evita falhas de memória RAM compartilhada (/dev/shm)
options.add_argument("--disable-gpu")            # Previne erros de hardware gráfico em servidores
options.add_argument("--disable-notifications")  # DBloqueia pop-ups nativos de push notifications

driver = webdriver.Chrome(options)

elemento = driver.find_element()

driver.execute_script('arguments[0].click()', elemento)
'''

# Configurações de download do Selenium
'''PASTA_DOWNLOADS = str(Path.home() / "Downloads")
prefs = {
   'download.default_directory': PASTA_DOWNLOADS,
   'download.prompt_for_download': False,          # Nao gergunta onde salvart
   'download.directory_upgrade': True,
   'plugins.always_open_pdf_externally': True      # Baixa o PDF em vez de abrir no navegador
}

options.add_experimental_option('prefs', prefs)
deriver = webdriver.Chrome(options=options)'''

# Para multiplas acoes, e acoes complexas
'''driver = webdriver.Chrome()

menu_suspenso = driver.find_element(By.ID, 'menu-elatorios')
opcoes_vendas = driver.find_element(By.ID, 'submenu-vendas')

(
   ActionChains(driver)
   .move_to_element(menu_suspenso)  # Move o mouse para o menu suspenso
   .pause(3)
   .move_to_element(opcoes_vendas)  # Move o mouse para a opção de vendas
   .click()                         # Clica na opção de vendas
   .perform()
)'''

# Para carregamentos de páginas
'''options = webdriver.ChromeOptions()

options.page_load_strategy = 'eager'  
   # 'eager => Retorna quando a DOM estiver pronta 
   # 'none => Obtem na hora

driver = webdriver.Chrome(options=options)'''

# Oculta a barra "O Chrome está sendo controlado por software de automação"
'''options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)

# Altera o User-Agent para uma assinatura de navegador comum
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

driver = webdriver.Chrome(options=options)

# Mascara a flag navigator.webdriver antes de qualquer script da página rodar
driver.execute_cdp_cmd(
   "Page.addScriptToEvaluateOnNewDocument",
   {"source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"}
)'''

# Cria um diretório permanente para armazenar a sessão do Chrome
PASTA_PERFIL = Path.cwd() / "perfil_chrome"

options = webdriver.ChromeOptions()
options.add_argument(f"--user-data-dir={PASTA_PERFIL}")

driver = webdriver.Chrome(options=options)
# Na primeira execução, faça login manualmente.
# Nas próximas, a sessão permanecerá autenticada sem exigir novas credenciais.