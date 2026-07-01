import "../styles/StatusBar.css";

function StatusBar({ topic, currentSpeaker, debateStatus }) {

    return (

        <div className="status-bar">

            <div className="status-card status-card--topic">

                <span className="status-card__icon" aria-hidden="true">📌</span>

                <div className="status-card__body">

                    <strong className="status-card__label">Topic</strong>

                    <p className="status-card__value">{topic}</p>

                </div>

            </div>

            <div className="status-card status-card--speaker">

                <span className="status-card__icon" aria-hidden="true">🎙</span>

                <div className="status-card__body">

                    <strong className="status-card__label">Current Speaker</strong>

                    <p className="status-card__value">{currentSpeaker}</p>

                </div>

            </div>

            <div className="status-card status-card--status">

                <span className="status-card__live" aria-hidden="true">

                    <span className="status-card__live-ring" />
                    <span className="status-card__live-dot" />

                </span>

                <div className="status-card__body">

                    <strong className="status-card__label">Debate Status</strong>

                    <p className="status-card__value status-card__value--live">{debateStatus}</p>

                </div>

            </div>

        </div>

    );

}

export default StatusBar;
