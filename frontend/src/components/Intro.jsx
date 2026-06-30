import { motion } from "framer-motion";

function Intro({ topic, setTopic, startDebate }) {
  return (
    <div className="intro">

      <motion.h1
        initial={{ opacity: 0, y: -40 }}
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
        The Next Generation of Model United Nations
      </motion.h2>

      <motion.p
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 1 }}
      >
        Experience intelligent diplomatic simulations powered by a multi-agent architecture.
      </motion.p>

      <motion.input
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 1.2 }}
        type="text"
        placeholder="Enter a global issue..."
        value={topic}
        onChange={(e) => setTopic(e.target.value)}
      />

      <motion.button
        whileHover={{ scale: 1.05 }}
        whileTap={{ scale: 0.95 }}
        onClick={startDebate}
      >
        Start Debate
      </motion.button>

    </div>
  );
}

export default Intro;