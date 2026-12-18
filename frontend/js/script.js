console.log("SCRIPT CARREGADO - VERSÃO NOVA");

const analysisForm = document.getElementById('analysisForm');
const resultContainer = document.getElementById('resultContainer');
const resultIcon = document.getElementById('resultIcon');
const resultTitle = document.getElementById('resultTitle');
const resultDescription = document.getElementById('resultDescription');

const resultStates = {
    idle: {
        className: 'result-idle',
        icon: 'ri-pulse-line',
        title: 'Aguardando análise...',
        description: 'Informe os parametros para inicias'
    },
    ready: {
        className: 'result-ready',
        icon: 'ri-checkbox-circle-line',
        title: 'Dados recebidos',
        description: 'Aguardando integração com o modelo de Machine Learning'
    },
    normal: {
        className: 'result-normal',
        icon: 'ri-checkbox-circle-line',
        title: 'Normal',
        description: 'Nenhuma anomalia identificada pelo modelo'
    },
    anomaly: {
        className: 'result-anomaly',
        icon: 'ri-error-warning-line',
        title: 'Anômalo',
        description: 'Possivel anomalia identificada pelo modelo'
    },
    error: {
        className: 'result-error',
        icon: 'ri-close-circle-line',
        title: 'Erro na analise',
        description: 'Não foi possivel realizar a análise'
    }
};


function getFormData() {
    return {
        pressure: document.getElementById('pressure').valueAsNumber,
        temperature: document.getElementById('temperature').valueAsNumber,
        speed: document.getElementById('speed').valueAsNumber
        // duration: document.getElementById('duration').valueAsNumber
    }
}

function validateFormData(data) {
    const validNumbers = Object.values(data).every(
        value => Number.isFinite(value)
    );

    return validNumbers
        && data.pressure >= 0
        && data.speed >= 0;
}

function updateResult(state) {
    const result = resultStates[state];

    if (!result) {
        return;
    }

    resultContainer.className = `result-content ${result.className}`;
    resultIcon.className = `${result.icon} result-icon`;
    resultTitle.textContent = result.title;
    resultDescription.textContent = result.description;
}

async function predict(data) {
    console.log("Dados enviados:", data);

    const response = await fetch(
        "http://localhost:5000/api/predict",
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        }
    );

    console.log("Status HTTP:", response.status);

    const responseText = await response.text();

    console.log("Resposta do backend:", responseText);

    const result = JSON.parse(responseText);

    if (!response.ok) {
        throw new Error(
            result.message || "Erro ao realizar a análise"
        );
    }

    return result;
}

async function handleSubmit(event) {
    event.preventDefault();

    const data = getFormData();
    if (!validateFormData(data)) {
        updateResult("error");
        return;
    }

    const button = document.getElementById("btnAnalyze");
   
    try{

        button.disabled = true;
        button.textContent = "Analisando...";

        const result = await predict(data);

        if (result.prediction === 0) {
            updateResult("normal");
        } else if (result.prediction == 1){
            updateResult("anomaly")
        } else{
             throw new Error("Classificação inválida.");
        }

        resultDescription.textContent = result.message
    } catch (error) {

        updateResult("error");

        resultDescription.textContent = error.message;

        console.error(error);

    } finally {

        button.disabled = false;

        button.innerHTML = `
            <i class="ri-scan-2-line" aria-hidden="true"></i>
            Realizar análise
        `;
    }
}

analysisForm.addEventListener("submit",  handleSubmit);