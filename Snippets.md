# jq 

## get the content from a stream

```bash
jq '.[] | select(type == "object" and has("content")) | .content'
```