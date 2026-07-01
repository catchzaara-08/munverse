import { useEffect, useState } from "react";

import "../styles/Moderator.css";

function Moderator({ message, stage }) {

    const [displayText, setDisplayText] = useState("");
    const [isTyping, setIsTyping] = useState(true);

    useEffect(() => {

        let index = 0;

        setDisplayText("");
        setIsTyping(true);

        const interval = setInterval(() => {

            if (index < message.length) {

                setDisplayText(message.substring(0, index + 1));

                index++;

            } else {

                setIsTyping(false);

                clearInterval(interval);

            }

        }, 18);

        return () => clearInterval(interval);

    }, [message]);

    return (

        <div className="moderator-panel">

            <div className="moderator-panel__header">

                <div className="moderator-avatar" aria-hidden="true">

                    <span className="moderator-avatar__ring" />

                    <span className="moderator-avatar__icon">🎙</span>

                </div>

                <div className="moderator-panel__meta">

                    <h2>Session Moderator</h2>

                    <span className="moderator-stage-badge">{stage}</span>

                </div>

                <span className="moderator-live-badge">

                    <span className="moderator-live-badge__dot" aria-hidden="true" />

                    Live

                </span>

            </div>

            <div className={`moderator-message ${isTyping ? "moderator-message--typing" : ""}`}>

                {displayText}

                {isTyping && <span className="moderator-message__cursor" aria-hidden="true" />}

            </div>

        </div>

    );

}

export default Moderator;
