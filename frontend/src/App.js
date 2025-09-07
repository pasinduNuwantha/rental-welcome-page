import React from "react";
import "./App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import LuxuryWelcome from "./components/LuxuryWelcome";

function App() {
  return (
    <div className="App">
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<LuxuryWelcome />} />
        </Routes>
      </BrowserRouter>
    </div>
  );
}

export default App;