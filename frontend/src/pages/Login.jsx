import { useState } from "react";
import { login } from "../services/authService";

export default function Login() {
  const [email, setEmail] = useState("");
  async function handleLogin() {
  try {
    const data = await login(email, password);

    localStorage.setItem(
      "token",
      data.access_token
    );

    alert("Login Successful!");

    window.location.reload();

  } catch (error) {
    alert("Invalid email or password");
    console.error(error);
  }
}


  const [password, setPassword] = useState("");

  return (
    <div className="min-h-screen bg-slate-950 flex items-center justify-center">
      <div className="w-full max-w-md bg-slate-900 rounded-2xl p-8 shadow-2xl border border-slate-800">

        <h1 className="text-4xl font-bold text-center text-white">
          StackVision
        </h1>

        <p className="text-slate-400 text-center mt-2 mb-8">
          Sign in to continue
        </p>

        <div className="space-y-5">

          <div>
            <label className="block text-slate-300 mb-2">
              Email
            </label>

            <input
              type="email"
              placeholder="alex@example.com"
              value={email}
              onChange={(e)=>setEmail(e.target.value)}
              className="w-full bg-slate-800 rounded-lg p-3 text-white outline-none border border-slate-700 focus:border-cyan-500"
            />
          </div>

          <div>
            <label className="block text-slate-300 mb-2">
              Password
            </label>

            <input
              type="password"
              placeholder="********"
              value={password}
              onChange={(e)=>setPassword(e.target.value)}
              className="w-full bg-slate-800 rounded-lg p-3 text-white outline-none border border-slate-700 focus:border-cyan-500"
            />
          </div>

          <button
  onClick={handleLogin}
  className="w-full bg-cyan-500 hover:bg-cyan-600 rounded-lg py-3 font-semibold transition"
>
  Login
</button>
        </div>

      </div>
    </div>
  );
}