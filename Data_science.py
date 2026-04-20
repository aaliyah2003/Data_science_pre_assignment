from pydriller import Repository
from pydriller.domain.commit import ModificationType

repo_url = "https://github.com/jclouds/jclouds.git"

issue_ids = ['JCLOUDS-27', 'JCLOUDS-43', 'JCLOUDS-276', 'JCLOUDS-435', 'JCLOUDS-1548']
issue_ids = [i.upper() for i in issue_ids]

total_commits = 0
total_dmm = 0

unique_files = set()

for commit in Repository(repo_url).traverse_commits():

    message = commit.msg.upper()

    if any(issue in message for issue in issue_ids):

        total_commits += 1

        size = commit.dmm_unit_size or 0
        complexity = commit.dmm_unit_complexity or 0
        interfacing = commit.dmm_unit_interfacing or 0

        total_dmm += size + complexity + interfacing

        for file in commit.modified_files:

            if file.change_type in {
                ModificationType.ADD,
                ModificationType.MODIFY,
                ModificationType.DELETE
            }:
                unique_files.add(file.new_path or file.old_path)


avg_files_changed = len(unique_files) / total_commits if total_commits else 0
avg_dmm_metric = total_dmm / total_commits if total_commits else 0


print("Total commits analyzed:", total_commits)
print("Average Number of Files Changed:", avg_files_changed)
print("Average DMM Metric:", avg_dmm_metric)