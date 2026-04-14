document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('cosmoForm');
    const calcBtn = document.getElementById('calculateBtn');
    const loader = document.getElementById('loader');
    const errorBox = document.getElementById('errorBox');
    const resultsSection = document.getElementById('resultsSection');

    const resAge = document.getElementById('resAge');
    const resDist = document.getElementById('resDist');
    const resVol = document.getElementById('resVol');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        errorBox.classList.add('hidden');
        resultsSection.classList.add('hidden');
        errorBox.innerHTML = '';

        const H0 = parseFloat(document.getElementById('H0').value);
        const Om0 = parseFloat(document.getElementById('Om0').value);
        const Ode0 = parseFloat(document.getElementById('Ode0').value);
        const z = parseFloat(document.getElementById('z').value);

        calcBtn.disabled = true;
        calcBtn.style.opacity = '0.5';
        loader.classList.remove('hidden');

        try {
            const response = await fetch('/api/v1/calculate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    H0: H0,
                    Om0: Om0,
                    Ode0: Ode0,
                    z: z
                })
            });

            const data = await response.json();

            if (!response.ok) {
                let errorMessage = 'Ocorreu um erro no servidor.';

                if (response.status === 422) {
                    errorMessage = 'Parâmetros inválidos. Verifique os valores inseridos.';
                } else if (response.status === 429) {
                    errorMessage = 'Limite de requisições excedido. Tente novamente em um minuto.';
                } else if (data.detail) {
                    errorMessage = typeof data.detail === 'string' ? data.detail : JSON.stringify(data.detail);
                }

                throw new Error(errorMessage);
            }

            resAge.value = data.age_gyr.toFixed(3);
            resDist.value = data.luminosity_distance_mpc.toLocaleString('pt-BR', { maximumFractionDigits: 2 });
            resVol.value = data.comoving_volume_gpc3.toLocaleString('pt-BR', { maximumFractionDigits: 2 });

            resultsSection.classList.remove('hidden');

        } catch (error) {
            console.error('API Error:', error);
            errorBox.textContent = error.message;
            errorBox.classList.remove('hidden');
        } finally {
            calcBtn.disabled = false;
            calcBtn.style.opacity = '1';
            loader.classList.add('hidden');
        }
    });

    const numberInputs = document.querySelectorAll('input[type="number"]');     
    numberInputs.forEach(input => {
        input.addEventListener('input', function() {
            if (this.checkValidity()) {
                this.style.borderColor = '#334155';
            } else {
                this.style.borderColor = '#ef4444';
            }
        });
    });
});