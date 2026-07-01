import { useState, useEffect } from "react";

import Intro from "./components/Intro";
import Loader from "./components/Loader";
import DebateRoom from "./components/DebateRoom";
import Resolution from "./components/Resolution";

function App() {

    const [stage, setStage] = useState("intro");
    const [topic, setTopic] = useState("");
    const [data, setData] = useState(null);

    async function startDebate() {

        try {

            setStage("loading");

            const response = await fetch(
                `http://127.0.0.1:8000/debate/${encodeURIComponent(topic)}`
            );

            if (!response.ok) {
                throw new Error("Backend Error");
            }

            const result = await response.json();

            console.log(result);

            setData(result.simulation);

            setStage("debate");

        } catch (error) {

            console.error(error);

            alert("Could not connect to backend.");

            setStage("intro");

        }

    }

    // ===========================
    // LIVE UPDATES
    // ===========================

    useEffect(() => {

        if (stage !== "debate") return;

        const interval = setInterval(async () => {

            try {

                const response = await fetch(
                    `http://127.0.0.1:8000/debate/${encodeURIComponent(topic)}`
                );

                const result = await response.json();

                setData(result.simulation);

            } catch (error) {

                console.log(error);

            }

        }, 3000);

        return () => clearInterval(interval);

    }, [stage, topic]);

    return (

        <>

            {stage === "intro" && (

                <Intro
                    topic={topic}
                    setTopic={setTopic}
                    startDebate={startDebate}
                />

            )}

            {stage === "loading" && (

                <Loader />

            )}

            {stage === "debate" && (

                <DebateRoom
                    data={data}
                    setStage={setStage}
                />

            )}

            {stage === "resolution" && (

                <Resolution
                    data={data}
                />

            )}

        </>

    );

}

export default App;