# source env.sh : the places and the name that the other files use. Set them first if yours are others.
export RM_WORK="${RM_WORK:?set RM_WORK to your scratch folder}"                      # saved pages and texts, outside every repository
export RM_ISSUES="${RM_ISSUES:-/home/user/issues__riskmandate}"                      # clone of Issues__RiskMandate, with push
export RM_SITE="${RM_SITE:-/home/user/risk-mandate/riskmandate.ai}"                  # clone of riskmandate.ai, read only
export RM_AGENT="${RM_AGENT:-cl-2.rm.picture@dinis}"
export RM_SESSION="${RM_SESSION:?set RM_SESSION to the link of your session}"
export RM_ACCOUNT="${RM_ACCOUNT:-DinisCruz}"                                         # the GitHub account of the Account: line
export RM_BRANCH="${RM_BRANCH:-cl-2}"                                                # branches are $RM_BRANCH/rm-N
export RM_REPO="repos/SovereignWebsite/Issues__RiskMandate"
rm_commit() { git commit -q -m "$1" -m "Agent: $RM_AGENT
Account: $RM_ACCOUNT
${RM_COAUTHOR:+Co-Authored-By: $RM_COAUTHOR
}Claude-Session: $RM_SESSION"; }
rm_pushed() { [ "$(git rev-parse HEAD)" = "$(git ls-remote origin "refs/heads/$1" | cut -f1)" ]; }
