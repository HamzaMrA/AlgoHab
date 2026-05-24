import { createContext, useContext, useEffect, useMemo, useState } from "react";

import { getMe, loginRequest, setAuthToken } from "../api.js";

const AuthContext = createContext(null);
const STORAGE_KEY = "algoritma_token";

export function AuthProvider({ children }) {
  const [token, setToken] = useState(() => localStorage.getItem(STORAGE_KEY));
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function init() {
      if (!token) {
        setAuthToken(null);
        setUser(null);
        setLoading(false);
        return;
      }
      setAuthToken(token);
      try {
        const me = await getMe();
        setUser(me);
      } catch (error) {
        setToken(null);
        localStorage.removeItem(STORAGE_KEY);
        setAuthToken(null);
        setUser(null);
      } finally {
        setLoading(false);
      }
    }
    init();
  }, [token]);

  const login = async (email, password) => {
    const data = await loginRequest(email, password);
    localStorage.setItem(STORAGE_KEY, data.access_token);
    setToken(data.access_token);
    setAuthToken(data.access_token);
    const me = await getMe();
    setUser(me);
    return me;
  };

  const logout = () => {
    localStorage.removeItem(STORAGE_KEY);
    setToken(null);
    setUser(null);
    setAuthToken(null);
  };

  const refreshMe = async () => {
    if (!token) return;
    const me = await getMe();
    setUser(me);
  };

  const value = useMemo(
    () => ({ user, token, login, logout, refreshMe, loading }),
    [user, token, loading]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error("useAuth must be used within AuthProvider");
  return ctx;
}
