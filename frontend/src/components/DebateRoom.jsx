import Header from "./Header";
import StatusBar from "./StatusBar";
import DelegatePanel from "./DelegatePanel";
import Moderator from "./Moderator";
import ResearchPanel from "./ResearchPanel";
import JudgePanel from "./JudgePanel";
import ResolutionPanel from "./ResolutionPanel";
import Timeline from "./Timeline";
import AgentStatus from "./AgentStatus";
import ProgressBar from "./ProgressBar";

import "../styles/DebateRoom.css";

function DebateRoom({ data }) {

    console.log("DebateRoom Data:", data);

    const currentSpeaker = data?.currentSpeaker || "Moderator";
    const stage = data?.stage || "Research";
    const progress = data?.progress || 0;
    const logs = data?.logs || [];

    const agents = [

        {
            icon: "📚",
            name: "Research Agent",
            status:
                progress >= 5
                    ? "✅ Completed"
                    : "🟢 Working..."
        },

        {
            icon: "🎙",
            name: "Moderator Agent",
            status:
                currentSpeaker === "Moderator"
                    ? "🟢 Speaking"
                    : progress > 15
                        ? "✅ Completed"
                        : "⚪ Waiting"
        },

        {
            icon: "🇮🇳",
            name: "India Delegate Agent",
            status:
                currentSpeaker === "India"
                    ? "🟢 Speaking"
                    : progress > 35
                        ? "✅ Completed"
                        : "⚪ Waiting"
        },

        {
            icon: "🇺🇸",
            name: "USA Delegate Agent",
            status:
                currentSpeaker === "USA"
                    ? "🟢 Speaking"
                    : progress > 55
                        ? "✅ Completed"
                        : "⚪ Waiting"
        },

        {
            icon: "🇨🇳",
            name: "China Delegate Agent",
            status:
                currentSpeaker === "China"
                    ? "🟢 Speaking"
                    : progress > 75
                        ? "✅ Completed"
                        : "⚪ Waiting"
        },

        {
            icon: "⚖",
            name: "Judge Agent",
            status:
                currentSpeaker === "Judge"
                    ? "🟢 Evaluating"
                    : progress > 90
                        ? "✅ Completed"
                        : "⚪ Waiting"
        },

        {
            icon: "📜",
            name: "Resolution Agent",
            status:
                currentSpeaker === "Resolution"
                    ? "🟢 Drafting"
                    : progress >= 100
                        ? "✅ Completed"
                        : "⚪ Waiting"
        }

    ];

    return (

        <div className="debate-room">

            <div className="debate-room__ambient" />

            <div className="debate-room__shell">

                <div className="debate-room__top-bar">

                    <Header />

                    <StatusBar
                        topic={data?.topic || "Climate Change"}
                        currentSpeaker={currentSpeaker}
                        debateStatus={data?.status || "Live Debate"}
                    />

                    <ProgressBar progress={progress} />

                </div>

                <div className="debate-room__workspace">

                    <div className="debate-room__main">

                        <Moderator
                            stage={stage}
                            message={
                                data?.moderator ||
                                "The debate session has started."
                            }
                        />

                        <section className="debate-room__section">

                            <div className="debate-room__section-label">

                                <span className="debate-room__section-tag">
                                    Live Floor
                                </span>

                                <h2 className="debate-room__section-title">
                                    United Nations Debate
                                </h2>

                            </div>

                            <div className="delegates-container">

                                <DelegatePanel
                                    country="India"
                                    flag="🇮🇳"
                                    status={
                                        currentSpeaker === "India"
                                            ? "🟢 Speaking"
                                            : "⚪ Waiting"
                                    }
                                    statement={
                                        data?.india ||
                                        "India delegate preparing statement..."
                                    }
                                />

                                <DelegatePanel
                                    country="USA"
                                    flag="🇺🇸"
                                    status={
                                        currentSpeaker === "USA"
                                            ? "🟢 Speaking"
                                            : "⚪ Waiting"
                                    }
                                    statement={
                                        data?.usa ||
                                        "USA delegate preparing statement..."
                                    }
                                />

                                <DelegatePanel
                                    country="China"
                                    flag="🇨🇳"
                                    status={
                                        currentSpeaker === "China"
                                            ? "🟢 Speaking"
                                            : "⚪ Waiting"
                                    }
                                    statement={
                                        data?.china ||
                                        "China delegate preparing statement..."
                                    }
                                />

                            </div>

                        </section>

                        <section className="debate-room__section">

                            <div className="debate-room__section-label">

                                <span className="debate-room__section-tag">
                                    AI Intelligence
                                </span>

                                <h2 className="debate-room__section-title">
                                    Research • Judge • Resolution
                                </h2>

                            </div>

                            <div className="bottom-panels">

                                <ResearchPanel
                                    research={
                                        data?.research ||
                                        "Research agent analysing..."
                                    }
                                />

                                <JudgePanel
                                    verdict={
                                        data?.judge ||
                                        "Judge waiting..."
                                    }
                                />

                                {/* Only show resolution after debate ends */}
                                {progress === 100 && (
                                    <ResolutionPanel
                                        resolution={
                                            data?.resolution ||
                                            "Resolution will appear here..."
                                        }
                                    />
                                )}

                            </div>

                        </section>

                    </div>

                    <aside className="debate-room__sidebar">

                        <div className="debate-room__sidebar-panel">

                            <AgentStatus agents={agents} />

                        </div>

                        <div className="debate-room__sidebar-panel">

                            <Timeline
                                currentStep={Math.floor(progress / 15)}
                            />

                        </div>

                        <div className="debate-room__sidebar-panel">

                            <h2 style={{ color: "#e8c547" }}>
                                📜 Live Event Log
                            </h2>

                            {
                                logs.length === 0
                                    ? (
                                        <p>No events yet...</p>
                                    )
                                    : (
                                        logs.map((log, index) => (

                                            <div
                                                key={index}
                                                style={{
                                                    padding: "10px",
                                                    marginTop: "10px",
                                                    background: "rgba(255,255,255,0.05)"
                                                }}
                                            >
                                                ✅ {log}
                                            </div>

                                        ))
                                    )
                            }

                        </div>

                    </aside>

                </div>

            </div>

        </div>

    );

}

export default DebateRoom;