const API_BASE = window.location.origin;
let sessionId = "ui_session_" + Math.random().toString(36).substr(2, 9);
let isDone = false;

// DOM Elements
const resetBtn = document.getElementById('reset-btn');
const difficultySelect = document.getElementById('difficulty-select');
const taskDesc = document.getElementById('task-desc');
const rewardVal = document.getElementById('reward-val');
const statusVal = document.getElementById('status-val');
const actionLogs = document.getElementById('action-logs');
const viewport = document.getElementById('viewport');
const debugForm = document.getElementById('manual-step-form');

// Initialize
async function init() {
    await resetEnvironment();

    resetBtn.addEventListener('click', resetEnvironment);
    debugForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const target = document.getElementById('manual-target').value;
        const value = document.getElementById('manual-value').value;
        
        let type = 'click_button';
        if (value) type = 'fill_form';
        
        if (!target) return;
        stepEnvironment({ type, target, value });
    });
}

async function resetEnvironment() {
    isDone = false;
    const diff = difficultySelect.value;
    
    // Update UI Loading state
    viewport.innerHTML = '<div class="loader">Loading Environment...</div>';
    statusVal.textContent = "Resetting...";
    statusVal.className = "value status-badge badge-active";
    rewardVal.textContent = "0.00";
    actionLogs.innerHTML = "";
    
    try {
        const res = await fetch(`${API_BASE}/reset`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ session_id: sessionId, difficulty: diff })
        });
        const data = await res.json();
        renderState(data);
        logAction('SYSTEM', 'Environment Reset (' + diff + ')');
    } catch (e) {
        console.error(e);
        viewport.innerHTML = '<div class="loader" style="color:var(--error)">API Connection Error</div>';
    }
}

async function stepEnvironment(actionObj) {
    if (isDone) {
        alert("Episode is finished. Please reset.");
        return;
    }
    
    try {
        const res = await fetch(`${API_BASE}/step`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ session_id: sessionId, action: actionObj })
        });
        const data = await res.json();
        
        let actionStr = `${actionObj.type} on <span class="target">${actionObj.target}</span>`;
        if(actionObj.value) actionStr += ` (val: ${actionObj.value})`;
        logAction('AGENT', actionStr, data.info.msg);
        
        renderState(data);
    } catch (e) {
        console.error(e);
    }
}

function renderState(responseData) {
    const { observation, reward, done } = responseData;
    
    taskDesc.textContent = observation.task_description;
    rewardVal.textContent = reward.toFixed(2);
    isDone = done;
    
    if (done) {
        statusVal.textContent = reward > 0 ? "Success" : "Failed";
        statusVal.className = reward > 0 ? "value status-badge badge-done" : "value status-badge badge-failed";
    } else {
        statusVal.textContent = "Running";
        statusVal.className = "value status-badge badge-active";
    }
    
    renderDOM(observation.ui_state.dom_elements, observation.ui_state.current_page);
}

function renderDOM(elements, pageName) {
    document.getElementById('current-url').textContent = `openenv://localhost/${pageName}`;
    viewport.innerHTML = `<h2>Page Content (${pageName})</h2><br/>`;
    
    elements.forEach(el => {
        let node;
        let wrapper = document.createElement('div');
        wrapper.className = "sim-element";
        
        if (el.type === 'button') {
            node = document.createElement('button');
            node.textContent = el.attributes.text || el.id;
            const styleClass = el.attributes.class || 'secondary';
            node.className = `sim-btn ${styleClass}`;
            node.onclick = () => stepEnvironment({ type: 'click_button', target: el.id, value: null });
        } else if (el.type === 'input') {
            node = document.createElement('input');
            node.className = "sim-input";
            node.type = el.attributes.type || 'text';
            node.placeholder = el.attributes.placeholder || '';
            node.value = el.attributes.value || '';
            node.onchange = (e) => stepEnvironment({ type: 'fill_form', target: el.id, value: e.target.value });
        }
        
        // Add ID badge for debugging above the node
        const idBadge = document.createElement('div');
        idBadge.style.fontSize = "0.75rem";
        idBadge.style.color = "#64748b";
        idBadge.style.marginBottom = "4px";
        idBadge.textContent = "ID: " + el.id;
        
        wrapper.appendChild(idBadge);
        if (node) wrapper.appendChild(node);
        viewport.appendChild(wrapper);
    });
}

function logAction(actor, actionHtml, resultMsg = '') {
    const li = document.createElement('li');
    li.className = 'log-item';
    li.innerHTML = `[<strong>${actor}</strong>] <span class="action">${actionHtml}</span><br/><em>>${resultMsg || 'Executed'}</em>`;
    actionLogs.appendChild(li);
    actionLogs.scrollTop = actionLogs.scrollHeight;
}

// Start
document.addEventListener('DOMContentLoaded', init);
