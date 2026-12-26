import { useState, useEffect } from "react";
import Login from "./Login";
import {
    startResearch,
    getStatus,
    approveResearch,
    getReport,
    downloadReport
} from "./api";

import "./App.css";

function ResearchDashboard({ onLogout }) {

    const [topic, setTopic] = useState("");
    const [mode, setMode] = useState("standard");
    const [runId, setRunId] = useState("");
    const [status, setStatus] = useState("idle");
    const [analysts, setAnalysts] = useState([]);
    const [report, setReport] = useState("");
    const [score, setScore] = useState(0);
    const [qualityPassed, setQualityPassed] = useState(false);
    const [error, setError] = useState("");

    async function handleStart() {
        try {
            setError("");
            setReport("");
            setAnalysts([]);
            setRunId("");
            setStatus("starting");

            const data = await startResearch(topic, mode);

            setRunId(data.run_id);
            setStatus("pending");

        } catch (err) {
            setError(err.message);
            setStatus("failed");
        }
    }

    async function handleApproval(approved) {
        try {
            setError("");
            setStatus("approving");

            await approveResearch(runId, approved);

            setStatus("pending");

        } catch (err) {
            setError(err.message);
            setStatus("awaiting_approval");
        }
    }

    useEffect(() => {

        if (!runId || !["pending", "running"].includes(status))
            return;

        let cancelled = false;
        let timer;

        async function poll() {
            try {
                const data = await getStatus(runId);

                if (cancelled) return;
                setError(""); // Clear previous error

                setAnalysts(data.analysts || []);

                

                if (data.status === "completed") {
                    const result = await getReport(runId);

                    if (cancelled) return;

                    setReport(result.report);
                    setScore(result.quality_score);
                    setQualityPassed(result.quality_passed);
                }

                setStatus(data.status);

                if (["pending", "running"].includes(data.status)) {
                    timer = setTimeout(poll, 3000);
                }

            } catch (err) {
                if (!cancelled) {
                    setError(err.message);
                    timer = setTimeout(poll, 5000);
                }
            }
        }

        poll();

        return () => {
            cancelled = true;
            clearTimeout(timer);
        };

    }, [runId, status]);

    return (
        <main className="container">

            <h1>AI Research Workbench</h1>

            <p>Multi-Agent Research Automation System</p>

            <textarea
                placeholder="Enter research topic..."
                value={topic}
                onChange={e => setTopic(e.target.value)}
            />

            <select
                value={mode}
                onChange={e => setMode(e.target.value)}
            >
                <option value="quick">Quick</option>
                <option value="standard">Standard</option>
                <option value="deep">Deep</option>
            </select>

            <button
                onClick={handleStart}
                disabled={
                    topic.trim().length < 3 ||
                    !["idle", "completed", "failed"].includes(status)
                }
            >
                Start Research
            </button>

            <h3>Status: {status}</h3>

            {error && <p className="error">{error}</p>}

            {status === "awaiting_approval" && (
                <section>
                    <h2>Generated Analysts</h2>

                    {analysts.map((analyst, index) => (
                        <div className="analyst" key={index}>
                            <h3>{analyst.name}</h3>
                            <p>{analyst.role}</p>
                            <p>{analyst.focus}</p>
                        </div>
                    ))}

                    <button onClick={() => handleApproval(true)}>
                        Approve Analysts
                    </button>

                    <button onClick={() => handleApproval(false)}>
                        Reject
                    </button>
                </section>
            )}

            {status === "completed" && (
                <section>

                    <h2>Final Research Report</h2>

                    <h3>Quality Score: {score}/100</h3>

                    {!qualityPassed && (
                        <p className="error">
                            Report did not meet quality criteria.
                        </p>
                    )}

                    <pre>{report}</pre>

                    {["pdf", "docx", "md"].map(format => (
                        <button
                            key={format}
                            onClick={async () => {
                                try {
                                    await downloadReport(runId, format);
                                } catch (err) {
                                    setError(err.message);
                                }
                            }}
                        >
                        Download {format.toUpperCase()}
                    </button>
                ))}

                </section>
            )}

            <button onClick={onLogout}>
              Logout
            </button>

        </main>
    );
}

function App() {

    const [token, setToken] = useState(
        sessionStorage.getItem("token")
    );

    function handleLogout() {
        sessionStorage.removeItem("token");
        setToken(null);
    }

    if (!token) {
        return <Login onLogin={setToken} />;
    }

    return (
        <ResearchDashboard onLogout={handleLogout} />
    );
}

export default App;

