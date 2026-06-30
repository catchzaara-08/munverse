import Header from "./Header";
import StatusBar from "./StatusBar";
import DelegatePanel from "./DelegatePanel";
import Moderator from "./Moderator";
import ResearchPanel from "./ResearchPanel";
import JudgePanel from "./JudgePanel";
import ResolutionPanel from "./ResolutionPanel";
import Timeline from "./Timeline";
import AgentStatus from "./AgentStatus";

import "../styles/DebateRoom.css";

function DebateRoom({ data }) {

    // This will come from backend
    const currentSpeaker = data?.currentSpeaker || "China";

    const agents = [

        { icon: "📚", name: "Research Agent", status: "✅ Completed" },

        { icon: "🎙", name: "Moderator", status: "✅ Completed" },

        {
            icon: "🇮🇳",
            name: "India Delegate",
            status: currentSpeaker === "India" ? "🟢 Speaking" : "⚪ Waiting"
        },

        {
            icon: "🇺🇸",
            name: "USA Delegate",
            status: currentSpeaker === "USA" ? "🟢 Speaking" : "⚪ Waiting"
        },

        {
            icon: "🇨🇳",
            name: "China Delegate",
            status: currentSpeaker === "China" ? "🟢 Speaking" : "⚪ Waiting"
        },

        {
            icon: "⚖",
            name: "Judge",
            status: "⚪ Waiting"
        },

        {
            icon: "📜",
            name: "Resolution Agent",
            status: "⚪ Waiting"
        }

    ];

    return (

        <div className="debate-room">

            <Header />

            <StatusBar
                topic={data?.topic || "AI Governance"}
                currentSpeaker={currentSpeaker}
                debateStatus={data?.status || "Live Debate"}
            />

            <Moderator
                stage={data?.stage || "Opening Statements"}
                message={data?.moderator || "Moderator is opening the debate..."}
            />

            <div className="delegates-container">

                <DelegatePanel
                    country="India"
                    flag="🇮🇳"
                    status={
                        currentSpeaker === "India"
                            ? "🟢 Speaking"
                            : "⚪ Waiting"
                    }
                    statement={data?.india || "Waiting..."}
                />

                <DelegatePanel
                    country="USA"
                    flag="🇺🇸"
                    status={
                        currentSpeaker === "USA"
                            ? "🟢 Speaking"
                            : "⚪ Waiting"
                    }
                    statement={data?.usa || "Waiting..."}
                />

                <DelegatePanel
                    country="China"
                    flag="🇨🇳"
                    status={
                        currentSpeaker === "China"
                            ? "🟢 Speaking"
                            : "⚪ Waiting"
                    }
                    statement={data?.china || "Waiting..."}
                />

            </div>

            <div className="bottom-panels">

                <ResearchPanel
                    research={data?.research || "Research loading..."}
                />

                <JudgePanel
                    verdict={data?.judge || "Judge is evaluating..."}
                />

                <ResolutionPanel
                    resolution={data?.resolution || "Resolution will appear here..."}
                />

            </div>

            <AgentStatus agents={agents} />

            <Timeline currentStep={2} />

        </div>

    );

}

export default DebateRoom;