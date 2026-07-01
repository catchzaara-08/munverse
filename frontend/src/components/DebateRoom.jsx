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

            <div className="debate-room__ambient" aria-hidden="true" />

            <div className="debate-room__shell">

                <div className="debate-room__top-bar">

                    <Header />

                    <StatusBar
                        topic={data?.topic || "AI Governance"}
                        currentSpeaker={currentSpeaker}
                        debateStatus={data?.status || "Live Debate"}
                    />

                </div>

                <div className="debate-room__workspace">

                    <div className="debate-room__main">

                        <section className="debate-room__section debate-room__section--moderator">

                            <Moderator
                                stage={data?.stage || "Opening Statements"}
                                message={data?.moderator || "Moderator is opening the debate..."}
                            />

                        </section>

                        <section className="debate-room__section debate-room__section--delegates">

                            <div className="debate-room__section-label">
                                <span className="debate-room__section-tag">Floor</span>
                                <h2 className="debate-room__section-title">Delegate Statements</h2>
                            </div>

                            <div className="delegates-container">

                                <div
                                    className={
                                        currentSpeaker === "India"
                                            ? "delegate-slot delegate-slot--speaking"
                                            : "delegate-slot"
                                    }
                                >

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

                                </div>

                                <div
                                    className={
                                        currentSpeaker === "USA"
                                            ? "delegate-slot delegate-slot--speaking"
                                            : "delegate-slot"
                                    }
                                >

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

                                </div>

                                <div
                                    className={
                                        currentSpeaker === "China"
                                            ? "delegate-slot delegate-slot--speaking"
                                            : "delegate-slot"
                                    }
                                >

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

                            </div>

                        </section>

                        <section className="debate-room__section debate-room__section--intel">

                            <div className="debate-room__section-label">
                                <span className="debate-room__section-tag">Intelligence</span>
                                <h2 className="debate-room__section-title">Research & Outcomes</h2>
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

                        </section>

                    </div>

                    <aside className="debate-room__sidebar">

                        <div className="debate-room__sidebar-panel">

                            <AgentStatus agents={agents} />

                        </div>

                        <div className="debate-room__sidebar-panel">

                            <Timeline currentStep={2} />

                        </div>

                    </aside>

                </div>

            </div>

        </div>

    );

}

export default DebateRoom;
