// Script para gerar dados de exemplo para demonstração em vídeo
// Copie e cole no console do navegador

const demoData = {
    atletas: [
        { codigo: "JOG009", nome: "Igor Souza", posicao: "Pivô", idade: 34, velocidade: 50, forca: 93, resistencia: 95, tatico: 82, tecnica: 81, aberta: 78, precisao: 90 },
        { codigo: "JOG010", nome: "Leonardo Alves", posicao: "Pivô", idade: 26, velocidade: 53, forca: 100, resistencia: 92, tatico: 85, tecnica: 71, aberta: 75, precisao: 83 },
        { codigo: "JOG011", nome: "Zachary Rocha", posicao: "Pivô", idade: 35, velocidade: 59, forca: 91, resistencia: 89, tatico: 80, tecnica: 73, aberta: 81, precisao: 84 }
    ],
    
    lancamentos: {
        "JOG009": [
            {x: -10.59, y: 4.45, resultado: "falhou", tempo: "00:03", defesa: "alta"},
            {x: 3.44, y: 7.92, resultado: "cesto", tempo: "00:08", defesa: "media"},
            {x: -3.47, y: -1.75, resultado: "cesto", tempo: "00:15", defesa: "baixa"},
            {x: 5.48, y: 0.56, resultado: "cesto", tempo: "00:22", defesa: "media"}
        ],
        "JOG010": [
            {x: -1.51, y: -1.23, resultado: "cesto", tempo: "00:02", defesa: "baixa"},
            {x: 4.9, y: 1.6, resultado: "cesto", tempo: "00:11", defesa: "alta"},
            {x: 7.76, y: 0.11, resultado: "cesto", tempo: "00:18", defesa: "media"}
        ],
        "JOG011": [
            {x: 1.01, y: 1.99, resultado: "cesto", tempo: "00:04", defesa: "media"},
            {x: -12.31, y: 6.66, resultado: "cesto", tempo: "00:12", defesa: "alta"},
            {x: 14.25, y: 8.5, resultado: "cesto", tempo: "00:20", defesa: "alta"}
        ]
    },

    // Para animações
    animacao: {
        duracao_total: "1m 30s",
        periodos: ["Abertura", "Meio", "Fechamento"],
        estatisticas: {
            total_acertos: 45,
            total_errados: 55,
            taxa_acerto: "45%"
        }
    }
};

// Função para exportar como JSON
function exportarDemo() {
    const dataStr = JSON.stringify(demoData, null, 2);
    const blob = new Blob([dataStr], {type: 'application/json'});
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'demo_scouting.json';
    a.click();
}

console.log("📊 Dados de demo carregados!");
console.log("🏀 Total de atletas:", demoData.atletas.length);
console.log("🎯 Total de lançamentos:", Object.values(demoData.lancamentos).flat().length);
console.log("Clique em exportarDemo() para baixar os dados");