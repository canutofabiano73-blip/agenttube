# agenttube

Pipeline de cortes e agendamento para o canal @canutoscorte360.

## Como funciona o dia a dia

1. **Você** coloca os vídeos com direito de uso em `inbox/` (fora do git) ou me envia o arquivo.
2. **O agente** escolhe os trechos com mais potencial, corta com `scripts/cut.sh`, escreve título, legenda com crédito e hashtags, e salva o pacote do dia em `plans/AAAA-MM-DD.json` com `approved_by_user: false`.
3. **Você** revisa o pacote e, no horário que escolher, muda para `approved_by_user: true` e roda o workflow **Publicar** (Actions → Publicar → Run workflow). É a sua autorização do dia.
4. **O GitHub Actions** envia os vídeos ao YouTube com `publishAt`, então cada um vira público no horário combinado.

Nada é publicado sem `approved_by_user: true`.

## Regras

- Só cortar vídeos com direito de uso, com crédito ao canal original na descrição.
- Não baixar vídeos do YouTube automaticamente.
- Limite da API do YouTube: cada upload gasta cota diária; ao chegar no limite, os restantes ficam para o dia seguinte.

## Credenciais (nunca no repositório)

Configure em Settings → Secrets and variables → Actions:

- `YT_CLIENT_ID`
- `YT_CLIENT_SECRET`
- `YT_REFRESH_TOKEN`

## Arquivos

- `scripts/cut.sh`: corta um trecho em MP4 vertical 1080x1920.
- `scripts/publish.py`: lê o plano aprovado e envia ao YouTube com agendamento.
- `plans/plan.example.json`: modelo do pacote diário.
- `.github/workflows/publish.yml`: workflow manual de publicação.
