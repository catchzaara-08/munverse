import { useEffect, useState } from "react";

function DelegatePanel({
    country,
    flag,
    status,
    statement = "",
    speaking
}) {

    const [displayText, setDisplayText] = useState("");

    useEffect(() => {

        if (!speaking) {
            setDisplayText("");
            return;
        }

        if (!statement) {
            setDisplayText("...");
            return;
        }

        let i = 0;

        setDisplayText("");

        const interval = setInterval(() => {

            if (i < statement.length) {

                setDisplayText(statement.substring(0, i + 1));
                i++;

            } else {

                clearInterval(interval);

            }

        }, 20);

        return () => clearInterval(interval);

    }, [statement, speaking]);

    return (

        <div className="delegate-panel">

            <div className="delegate-header">

                <h2>
                    {flag} {country}
                </h2>

                <span className="status">
                    {status}
                </span>

            </div>

            <div className="delegate-statement">

                {speaking
                    ? displayText
                    : "🕒 Waiting for floor..."
                }

            </div>

        </div>

    );

}

export default DelegatePanel;
