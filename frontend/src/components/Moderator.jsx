import { useEffect, useState } from "react";

import "../styles/Moderator.css";

function Moderator({ message = "", stage }) {

    const [displayText, setDisplayText] = useState("");
    const [isTyping, setIsTyping] = useState(false);

    useEffect(() => {

        if (!message) {
            setDisplayText("Waiting for the moderator...");
            setIsTyping(false);
            return;
        }

        let index = 0;

        setDisplayText("");
        setIsTyping(true);

        const interval = setInterval(() => {

            index++;

            setDisplayText(message.substring(0, index));

            if (index >= message.length) {
                clearInterval(interval);
                setIsTyping(false);
            }

        }, 20);

        return () => clearInterval(interval);

    }, [message]);

    return (

        <div className="moderator-panel">

            <div className="moderator-panel__header">

                <div className="moderator-avatar">

                    <span className="moderator-avatar__ring"></span>

                    <span className="moderator-avatar__icon">
                        🎙
                    </span>

                </div>

                <div className="moderator-panel__meta">

                    <h2>Session Moderator</h2>

                    <span className="moderator-stage-badge">
                        {stage}
                    </span>

                </div>

                <span className="moderator-live-badge">

                    <span className="moderator-live-badge__dot"></span>

                    Live

                </span>

            </div>

            <div
                className={`moderator-message ${
                    isTyping ? "moderator-message--typing" : ""
                }`}
            >

                {displayText}

                {isTyping && (
                    <span className="moderator-message__cursor">|</span>
                )}

            </div>

        </div>

    );

}

export default Moderator;