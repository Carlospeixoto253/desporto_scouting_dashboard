#!/usr/bin/env python3
"""
Gerador de Dashboard Web Estático com Editor
Cria uma página HTML com todos os dados dos atletas e painel de edição
"""

import json

# Carregar dados
with open('data/atletas.json', 'r', encoding='utf-8') as f:
    atletas = json.load(f)

# Calcular médias
for a in atletas:
    attrs = ['velocidade', 'forca', 'resistencia', 'tatico', 'tecnica', 'aberta', 'precisao']
    a['media_geral'] = round(sum(a.get(x, 0) for x in attrs) / len(attrs), 2)
    a['acertos'] = sum(1 for l in a.get('lancamentos', []) if l.get('resultado') == 'cesto')
    a['total_lancamentos'] = len(a.get('lancamentos', []))

# Ordenar por média
atletas.sort(key=lambda x: x['media_geral'], reverse=True)

html = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🏀 Dashboard de Scouting - Basquetebol Adaptado</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #1e3d59 0%, #2c5282 100%);
            color: #fff;
            min-height: 100vh;
            padding: 20px;
        }
        .container { max-width: 1400px; margin: 0 auto; }
        h1 {
            text-align: center;
            font-size: 2.5rem;
            margin-bottom: 10px;
            color: #fff;
        }
        .subtitle {
            text-align: center;
            color: #a0c4ff;
            margin-bottom: 30px;
            font-size: 1.1rem;
        }
        .stats {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-bottom: 30px;
        }
        .stat-card {
            background: rgba(255,255,255,0.15);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 20px;
            text-align: center;
            border: 1px solid rgba(255,255,255,0.2);
        }
        .stat-value { font-size: 2rem; font-weight: bold; color: #4ecca3; }
        .stat-label { font-size: 0.9rem; color: #a0c4ff; }
        .actions-bar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
            flex-wrap: wrap;
            gap: 15px;
        }
        .search-box {
            display: flex;
            gap: 10px;
            flex: 1;
            max-width: 500px;
        }
        .search-box input {
            flex: 1;
            padding: 12px 20px;
            border: none;
            border-radius: 25px;
            font-size: 1rem;
        }
        .btn {
            padding: 12px 25px;
            background: #4ecca3;
            color: #1e3d59;
            border: none;
            border-radius: 25px;
            cursor: pointer;
            font-weight: bold;
            transition: background 0.3s;
        }
        .btn:hover { background: #45b394; }
        .btn-secondary {
            background: #3498db;
            color: #fff;
        }
        .btn-secondary:hover { background: #2980b9; }
        .filters {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
            flex-wrap: wrap;
        }
        .filter-btn {
            padding: 10px 20px;
            background: rgba(255,255,255,0.2);
            border: 1px solid rgba(255,255,255,0.3);
            border-radius: 20px;
            cursor: pointer;
            transition: all 0.3s;
            color: #fff;
        }
        .filter-btn:hover { background: rgba(255,255,255,0.3); }
        .filter-btn.active { background: #4ecca3; color: #1e3d59; }
        table {
            width: 100%;
            border-collapse: collapse;
            background: rgba(255,255,255,0.95);
            border-radius: 15px;
            overflow: hidden;
            color: #1e3d59;
        }
        th, td {
            padding: 12px 15px;
            text-align: left;
        }
        th {
            background: #1e3d59;
            color: #fff;
            font-weight: 600;
        }
        tr:nth-child(even) { background: #f8f9fa; }
        tr:hover { background: #e9ecef; }
        .atleta-link {
            color: #1e3d59;
            text-decoration: none;
            font-weight: 600;
            cursor: pointer;
        }
        .atleta-link:hover { text-decoration: underline; }
        .badge {
            display: inline-block;
            padding: 4px 10px;
            border-radius: 15px;
            font-size: 0.8rem;
            font-weight: 600;
            color: #fff;
        }
        .badge-armador { background: #6c757d; }
        .badge-extremo-direito { background: #007bff; }
        .badge-extremo-esquerdo { background: #862e9c; }
        .badge-lateral-direito { background: #fd7e14; }
        .badge-lateral-esquerdo { background: #20c997; }
        .badge-centroavante { background: #dc3545; }
        .badge-pivô { background: #6f42c1; }
        .media-bar {
            background: #e9ecef;
            border-radius: 10px;
            height: 15px;
            overflow: hidden;
            margin-top: 5px;
        }
        .media-fill {
            height: 100%;
            background: linear-gradient(90deg, #4ecca3, #20c997);
        }
        .modal {
            display: none;
            position: fixed;
            top: 0; left: 0;
            width: 100%; height: 100%;
            background: rgba(0,0,0,0.8);
            z-index: 1000;
            align-items: center;
            justify-content: center;
        }
        .modal-content {
            background: #fff;
            color: #1e3d59;
            border-radius: 15px;
            max-width: 600px;
            max-height: 90vh;
            overflow-y: auto;
            padding: 30px;
            position: relative;
            width: 90%;
        }
        .close-btn {
            position: absolute;
            top: 15px;
            right: 20px;
            font-size: 1.5rem;
            cursor: pointer;
        }
        .form-group {
            margin-bottom: 15px;
        }
        .form-group label {
            display: block;
            font-weight: 600;
            margin-bottom: 5px;
        }
        .form-group input, .form-group select {
            width: 100%;
            padding: 10px;
            border: 1px solid #ddd;
            border-radius: 8px;
            font-size: 1rem;
        }
        .attrs-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 10px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🏀 Dashboard de Scouting</h1>
        <p class="subtitle">Basquetebol Adaptado - Análise e Edição de Atletas</p>

        <!-- Estatísticas -->
        <div class="stats">
            <div class="stat-card">
                <div class="stat-value" id="totalAtletas">''' + str(len(atletas)) + '''</div>
                <div class="stat-label">Total de Atletas</div>
            </div>
            <div class="stat-card">
                <div class="stat-value" id="mediaTime">0.00</div>
                <div class="stat-label">Média Geral do Time</div>
            </div>
            <div class="stat-card">
                <div class="stat-value" id="totalVideos">0</div>
                <div class="stat-label">Vídeos Disponíveis</div>
            </div>
            <div class="stat-card">
                <div class="stat-value" id="totalLancamentos">0</div>
                <div class="stat-label">Lançamentos</div>
            </div>
        </div>

        <!-- Barra de Ações -->
        <div class="actions-bar">
            <div class="search-box">
                <input type="text" id="searchInput" placeholder="Procurar atleta por nome..." oninput="filtrarTabela()">
                <button class="btn" onclick="filtrarTabela()">🔍</button>
            </div>
            <div>
                <button class="btn btn-secondary" onclick="abrirModalNovo()">➕ Novo Atleta</button>
                <button class="btn" onclick="baixarJson()">💾 Salvar Dados (JSON)</button>
            </div>
        </div>

        <!-- Filtros de Posição -->
        <div class="filters" id="filtersContainer">
            <button class="filter-btn active" onclick="filtrarPosicao('todos')">Todos</button>
        </div>

        <!-- Tabela -->
        <table>
            <thead>
                <tr>
                    <th>#</th>
                    <th>Código</th>
                    <th>Nome</th>
                    <th>Posição</th>
                    <th>Idade</th>
                    <th>Média</th>
                    <th>Ações</th>
                </tr>
            </thead>
            <tbody id="tableBody">
            </tbody>
        </table>
    </div>

    <!-- Modal de Edição/Adição -->
    <div id="atletaModal" class="modal">
        <div class="modal-content">
            <span class="close-btn" onclick="fecharModal()">&times;</span>
            <h2 id="modalTitle" style="margin-bottom: 20px;">Editar Atleta</h2>

            <form id="atletaForm" onsubmit="salvarAtleta(event)">
                <input type="hidden" id="editIndex">
                <div class="form-group">
                    <label>Código:</label>
                    <input type="text" id="formCodigo" required>
                </div>
                <div class="form-group">
                    <label>Nome:</label>
                    <input type="text" id="formNome" required>
                </div>
                <div class="form-group">
                    <label>Posição:</label>
                    <select id="formPosicao">
                        <option value="Armador">Armador</option>
                        <option value="Extremo Direito">Extremo Direito</option>
                        <option value="Extremo Esquerdo">Extremo Esquerdo</option>
                        <option value="Lateral Direito">Lateral Direito</option>
                        <option value="Lateral Esquerdo">Lateral Esquerdo</option>
                        <option value="Centroavante">Centroavante</option>
                        <option value="Pivô">Pivô</option>
                    </select>
                </div>
                <div class="form-group">
                    <label>Idade:</label>
                    <input type="number" id="formIdade" min="15" max="60" required>
                </div>

                <h3 style="margin: 15px 0 10px; color: #1e3d59;">Atributos (0-100)</h3>
                <div class="attrs-grid">
                    <div class="form-group"><label>Velocidade:</label><input type="number" id="formVelocidade" min="0" max="100" required></div>
                    <div class="form-group"><label>Força:</label><input type="number" id="formForca" min="0" max="100" required></div>
                    <div class="form-group"><label>Resistência:</label><input type="number" id="formResistencia" min="0" max="100" required></div>
                    <div class="form-group"><label>Tático:</label><input type="number" id="formTatico" min="0" max="100" required></div>
                    <div class="form-group"><label>Técnica:</label><input type="number" id="formTecnica" min="0" max="100" required></div>
                    <div class="form-group"><label>Aberta:</label><input type="number" id="formAberta" min="0" max="100" required></div>
                    <div class="form-group"><label>Precisão:</label><input type="number" id="formPrecisao" min="0" max="100" required></div>
                </div>

                <div class="form-group" style="margin-top: 15px;">
                    <label>Link do Vídeo (YouTube):</label>
                    <input type="text" id="formVideo">
                </div>

                <button type="submit" class="btn" style="width: 100%; margin-top: 20px;">Salvar Atleta</button>
            </form>
        </div>
    </div>

    <script>
        let atletas = ''' + json.dumps(atletas) + ''';
        let posicaoAtual = 'todos';

        function calcularMedia(a) {
            const attrs = [a.velocidade, a.forca, a.resistencia, a.tatico, a.tecnica, a.aberta, a.precisao];
            const sum = attrs.reduce((acc, val) => acc + val, 0);
            return Number((sum / attrs.length).toFixed(2));
        }

        function atualizarEstatisticas() {
            document.getElementById('totalAtletas').textContent = atletas.length;

            const somaMedias = atletas.reduce((acc, a) => acc + calcularMedia(a), 0);
            const mediaGeralTime = atletas.length > 0 ? (somaMedias / atletas.length).toFixed(2) : 0;
            document.getElementById('mediaTime').textContent = mediaGeralTime;

            const totalVideos = atletas.filter(a => a.video && a.video.trim() !== '').length;
            document.getElementById('totalVideos').textContent = totalVideos;

            const totalLanc = atletas.reduce((acc, a) => acc + (a.lancamentos ? a.lancamentos.length : 0), 0);
            document.getElementById('totalLancamentos').textContent = totalLanc;
        }

        function renderizarFiltros() {
            const posicoes = {};
            atletas.forEach(a => {
                posicoes[a.posicao] = (posicoes[a.posicao] || 0) + 1;
            });

            let html = `<button class="filter-btn ${posicaoAtual === 'todos' ? 'active' : ''}" onclick="filtrarPosicao('todos')">Todos (${atletas.length})</button>`;
            for (const [pos, qtd] of Object.entries(posicoes).sort()) {
                html += `<button class="filter-btn ${posicaoAtual === pos ? 'active' : ''}" onclick="filtrarPosicao('${pos}')">${pos} (${qtd})</button>`;
            }
            document.getElementById('filtersContainer').innerHTML = html;
        }

        function renderizarTabela() {
            atletas.sort((a, b) => calcularMedia(b) - calcularMedia(a));

            const search = document.getElementById('searchInput').value.toLowerCase();
            const tbody = document.getElementById('tableBody');
            tbody.innerHTML = '';

            let index = 1;
            atletas.forEach((a, origIndex) => {
                const media = calcularMedia(a);
                const matchPos = posicaoAtual === 'todos' || a.posicao === posicaoAtual;
                const matchSearch = a.nome.toLowerCase().includes(search) || a.codigo.toLowerCase().includes(search);

                if (matchPos && matchSearch) {
                    const badgeClass = 'badge-' + a.posicao.toLowerCase().replace(/\\s+/g, '-');
                    const tr = document.createElement('tr');
                    tr.innerHTML = `
                        <td>${index++}</td>
                        <td><strong>${a.codigo}</strong></td>
                        <td><a class="atleta-link" onclick="abrirModalEditar(${origIndex})">${a.nome}</a></td>
                        <td><span class="badge ${badgeClass}">${a.posicao}</span></td>
                        <td>${a.idade}</td>
                        <td>
                            ${media}
                            <div class="media-bar"><div class="media-fill" style="width: ${media}%"></div></div>
                        </td>
                        <td>
                            <button class="btn" style="padding: 5px 10px; font-size: 0.8rem;" onclick="abrirModalEditar(${origIndex})">✏️ Editar</button>
                            <button class="btn" style="padding: 5px 10px; font-size: 0.8rem; background: #e74c3c; color: #fff;" onclick="excluirAtleta(${origIndex})">🗑️</button>
                        </td>
                    `;
                    tbody.appendChild(tr);
                }
            });

            atualizarEstatisticas();
            renderizarFiltros();
        }

        function filtrarPosicao(pos) {
            posicaoAtual = pos;
            renderizarTabela();
        }

        function filtrarTabela() {
            renderizarTabela();
        }

        function abrirModalNovo() {
            document.getElementById('modalTitle').textContent = 'Adicionar Novo Atleta';
            document.getElementById('editIndex').value = '-1';
            document.getElementById('atletaForm').reset();
            document.getElementById('formCodigo').value = 'JOG' + String(atletas.length + 1).padStart(3, '0');
            document.getElementById('atletaModal').style.display = 'flex';
        }

        function abrirModalEditar(index) {
            const a = atletas[index];
            document.getElementById('modalTitle').textContent = 'Editar Atleta: ' + a.nome;
            document.getElementById('editIndex').value = index;
            document.getElementById('formCodigo').value = a.codigo;
            document.getElementById('formNome').value = a.nome;
            document.getElementById('formPosicao').value = a.posicao;
            document.getElementById('formIdade').value = a.idade;
            document.getElementById('formVelocidade').value = a.velocidade;
            document.getElementById('formForca').value = a.forca;
            document.getElementById('formResistencia').value = a.resistencia;
            document.getElementById('formTatico').value = a.tatico;
            document.getElementById('formTecnica').value = a.tecnica;
            document.getElementById('formAberta').value = a.aberta;
            document.getElementById('formPrecisao').value = a.precisao;
            document.getElementById('formVideo').value = a.video || '';
            document.getElementById('atletaModal').style.display = 'flex';
        }

        function fecharModal() {
            document.getElementById('atletaModal').style.display = 'none';
        }

        function salvarAtleta(e) {
            e.preventDefault();
            const index = parseInt(document.getElementById('editIndex').value);

            const novoAtleta = {
                codigo: document.getElementById('formCodigo').value,
                nome: document.getElementById('formNome').value,
                posicao: document.getElementById('formPosicao').value,
                idade: parseInt(document.getElementById('formIdade').value),
                velocidade: parseInt(document.getElementById('formVelocidade').value),
                forca: parseInt(document.getElementById('formForca').value),
                resistencia: parseInt(document.getElementById('formResistencia').value),
                tatico: parseInt(document.getElementById('formTatico').value),
                tecnica: parseInt(document.getElementById('formTecnica').value),
                aberta: parseInt(document.getElementById('formAberta').value),
                precisao: parseInt(document.getElementById('formPrecisao').value),
                video: document.getElementById('formVideo').value,
                lancamentos: index >= 0 && atletas[index].lancamentos ? atletas[index].lancamentos : []
            };

            if (index >= 0) {
                atletas[index] = novoAtleta;
            } else {
                atletas.push(novoAtleta);
            }

            fecharModal();
            renderizarTabela();
        }

        function excluirAtleta(index) {
            if (confirm(`Tem certeza que deseja excluir ${atletas[index].nome}?`)) {
                atletas.splice(index, 1);
                renderizarTabela();
            }
        }

        function baixarJson() {
            const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(atletas, null, 2));
            const downloadAnchor = document.createElement('a');
            downloadAnchor.setAttribute("href", dataStr);
            downloadAnchor.setAttribute("download", "atletas.json");
            document.body.appendChild(downloadAnchor);
            downloadAnchor.click();
            downloadAnchor.remove();
            alert("✅ Arquivo 'atletas.json' baixado com sucesso! Substitua o arquivo na pasta 'data/' do projeto.");
        }

        // Inicializar
        renderizarTabela();
    </script>
</body>
</html>'''

# Salvar
with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("✅ Dashboard web interativo com editor criado: dashboard.html")
print(f"   - {len(atletas)} atletas carregados")