import { useState } from "react";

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

            // Store only the simulation object
            setData(result.simulation);

            setStage("debate");

        } catch (error) {

            console.error(error);

            alert("Could not connect to backend.");

            setStage("intro");

        }

    }

    return (

        <>

            {stage === "intro" && (

                <Intro
                    setStage={setStage}
                    topic={topic}
                    setTopic={setTopic}
                    startDebate={startDebate}
                />

            )}

            {stage === "loading" && <Loader />}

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