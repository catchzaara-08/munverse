import { useEffect, useState } from "react";
import { motion } from "framer-motion";

import "../styles/Loader.css";

const loadingSteps = [
  "🔍 Initializing Research Agent...",
  "🎙 Preparing Moderator...",
  "🇮🇳 Inviting India Delegate...",
  "🇺🇸 Inviting USA Delegate...",
  "🇨🇳 Inviting China Delegate...",
  "⚖ Preparing Judge...",
  "📜 Drafting Resolution Framework...",
  "🏛 Opening General Assembly..."
];

function Loader() {

  const [step, setStep] = useState(0);

  useEffect(() => {

    const interval = setInterval(() => {

      setStep((prev) => {

        if (prev < loadingSteps.length - 1) {
          return prev + 1;
        }

        clearInterval(interval);

        return prev;

      });

    }, 1500);

    return () => clearInterval(interval);

  }, []);

  return (

    <div className="loader-container">

      <motion.h1

        initial={{ opacity: 0, y: -30 }}

        animate={{ opacity: 1, y: 0 }}

        transition={{ duration: 1 }}

      >
        🌍 MUNVerse
      </motion.h1>

      <motion.h2

        initial={{ opacity: 0 }}

        animate={{ opacity: 1 }}

        transition={{ delay: 0.5 }}

      >
        United Nations General Assembly
      </motion.h2>

      <motion.p

        key={step}

        initial={{ opacity: 0 }}

        animate={{ opacity: 1 }}

        exit={{ opacity: 0 }}

      >
        {loadingSteps[step]}
      </motion.p>

      <div className="progress-bar">

        <motion.div

          className="progress"

          initial={{ width: "0%" }}

          animate={{
            width: `${((step + 1) / loadingSteps.length) * 100}%`
          }}

          transition={{ duration: 1 }}

        />

      </div>

    </div>

  );

}

export default Loader;