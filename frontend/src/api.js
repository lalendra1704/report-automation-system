const BASE_URL = "/api/v1";

async function request(path, options = {}) {
    const token = sessionStorage.getItem("token");

    const response = await fetch(`${BASE_URL}${path}`, {
        ...options,
        headers: {
            "Content-Type": "application/json",
            ...options.headers,
            ...(token ? {
                Authorization: `Bearer ${token}`
            } : {})
        }
    });

    if (response.status === 401 && !path.startsWith("/auth/")) {
        sessionStorage.removeItem("token");
        window.location.reload();
    }

    if (!response.ok) {
        throw new Error(await response.text());
    }

    return response.json();
}

export function startResearch(topic, mode) {
    return request("/research", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            topic,
            mode,
            instructions: ""
        })
    });
}

export function getStatus(runId) {
    return request(`/research/${runId}`);
}

export function approveResearch(runId, approved) {
    return request(`/research/${runId}/approve`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ approved })
    });
}

export function getReport(runId) {
    return request(`/research/${runId}/report`);
}

export async function downloadReport(runId, format) {

    const token = sessionStorage.getItem("token");

    const response = await fetch(
        `${BASE_URL}/research/${runId}/download?format=${format}`,
        {
            headers: {
                Authorization: `Bearer ${token}`
            }
        }
    );

    if (response.status === 401) {
        sessionStorage.removeItem("token");
        window.location.reload();
        return;
    }

    if (!response.ok) {
        throw new Error("Download failed");
    }

    const blob = await response.blob();
    const url = URL.createObjectURL(blob);

    const link = document.createElement("a");

    link.href = url;
    link.download = `research-report.${format}`;
    link.click();

    setTimeout(() => URL.revokeObjectURL(url), 1000);
}

export function register(username, password) {
    return request("/auth/register", {
        method: "POST",
        body: JSON.stringify({ username, password })
    });
}

export function login(username, password) {
    return request("/auth/login", {
        method: "POST",
        body: JSON.stringify({ username, password })
    });
}