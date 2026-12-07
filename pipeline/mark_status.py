import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from db_utils import update_video

parser = argparse.ArgumentParser()
parser.add_argument("--video", required=True)
parser.add_argument("--status", required=True)
parser.add_argument("--strategy-done", type=int, default=None)
parser.add_argument("--validated", type=int, default=None)
args = parser.parse_args()

fields = {"status": args.status}
if args.strategy_done is not None:
    fields["strategy_analysis_completed"] = args.strategy_done
if args.validated is not None:
    fields["validated"] = args.validated

update_video(args.video, **fields)
print(f"Updated {args.video}: {fields}")
