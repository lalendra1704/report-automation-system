import { useState } from "react";
import { login, register } from "./api";

export default function Login({ onLogin }) {

    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const [isRegister, setIsRegister] = useState(false);
    const [error, setError] = useState("");

    async function handleSubmit(e) {
        e.preventDefault();
        setError("");

        try {
            if (isRegister) {
                await register(username, password);
                setIsRegister(false);
                return;
            }

            const data = await login(username, password);

            sessionStorage.setItem(
                "token", data.access_token
            );

            onLogin(data.access_token);

        } catch (err) {
            setError(err.message);
        }
    }

    return (
        <main className="container">

            <h1>AI Research Workbench</h1>

            <h2>{isRegister ? "Register" : "Login"}</h2>

            <form onSubmit={handleSubmit}>

                <input
                    placeholder="Username"
                    value={username}
                    onChange={e => setUsername(e.target.value)}
                    required
                />

                <input
                    type="password"
                    placeholder="Password"
                    value={password}
                    onChange={e => setPassword(e.target.value)}
                    required
                />

                <button type="submit">
                    {isRegister ? "Register" : "Login"}
                </button>

            </form>

            <button onClick={() => {
                setIsRegister(!isRegister);
                setError("");
            }}>
                {isRegister ? "Go to Login" : "Create Account"}
            </button>

            {error && <p className="error">{error}</p>}

        </main>
    );
}